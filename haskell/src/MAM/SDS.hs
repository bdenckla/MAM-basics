{-# LANGUAGE OverloadedStrings #-}
-- SPDX-License-Identifier: GPL-3.0-only
module MAM.SDS (applySds, SdsError(..), inventory) where

import Control.Monad (foldM, unless, when)
import Data.Aeson (Value(..), eitherDecode, toJSON)
import qualified Data.Aeson.Key as K
import qualified Data.Aeson.KeyMap as KM
import Data.List (isSuffixOf, sortOn)
import qualified Data.Map.Strict as M
import Data.Scientific (floatingOrInteger)
import qualified Data.Set as S
import qualified Data.Text as T
import qualified Data.Vector as V
import MAM.Tables (tablesJSON)

data Step = Index Int | Field T.Text deriving (Eq, Ord, Show)
type Path = [Step]
data SdsError = SdsError { kind :: T.Text, message :: T.Text, path :: T.Text } deriving (Eq, Show)
type Check a = Either SdsError a
data Address = Address Path Int deriving (Eq, Ord, Show)
data Fragment = Fragment Path Int String deriving (Eq, Show)
type Pending = [[Fragment]]
data Walk = Walk { atoms :: [[Fragment]], aliases :: M.Map Address [Address] }
data Template = Template T.Text T.Text [T.Text] (KM.KeyMap Value) Path
data Piece = Piece String (Maybe Path)

need :: Bool -> String -> Path -> Check ()
need ok msg p = unless ok (Left (SdsError "SDSError" (T.pack msg) (T.pack (show p))))
obj :: Value -> Path -> Check (KM.KeyMap Value)
obj (Object o) _ = Right o
obj _ p = need False "expected object" p >> Right KM.empty
arr :: Value -> Path -> Check [Value]
arr (Array a) _ = Right (V.toList a)
arr _ p = need False "expected array" p >> Right []
str :: Value -> Path -> Check String
str (String s) _ = Right (T.unpack s)
str _ p = need False "expected string" p >> Right []
field :: KM.KeyMap Value -> T.Text -> Path -> Check Value
field o k p = maybe (need False "missing field" (p ++ [Field k]) >> Right Null) Right (KM.lookup (K.fromText k) o)
keys :: Value -> [T.Text] -> Path -> Check (KM.KeyMap Value)
keys v names p = do
  o <- obj v p
  need (S.fromList (map K.toText (KM.keys o)) == S.fromList names) "unknown or missing fields" p
  pure o
position :: Value -> Int -> Check Int
position (Number n) minimumValue = case floatingOrInteger n :: Either Double Integer of
  Right i | i >= toInteger minimumValue && i <= 9007199254740991 -> Right (fromInteger i)
  _ -> need False "invalid position" [] >> Right 0
position _ _ = need False "invalid position kind" [] >> Right 0
inString :: Char -> String -> Bool
inString = elem
notInString :: Char -> String -> Bool
notInString = notElem
letter :: Char -> Bool
letter c = c >= '\x5d0' && c <= '\x5ea'
point :: Char -> Bool
point c = c == '\x5b0' || c == '\x5bc'
dependency :: Char -> Bool
dependency c = (c >= '\x5b0' && c <= '\x5bd') || c `inString` "\x5c1\x5c2\x5c7\x5c8\x5c9\xfb1e"
other :: Char -> Bool
other c = (c >= '\x591' && c <= '\x5af') || (c >= '\x5be' && c <= '\x5c0') || (c >= '\x5c3' && c <= '\x5c6') || c `inString` "\x34f ~"
silluqMark :: Char -> Bool
silluqMark c = (c >= '\x591' && c <= '\x5bd') || c `inString` "\x5bf\x5c1\x5c2\x5c4\x5c5\x5c7\x5c8\x5c9\xfb1e"
priority :: Char -> Int
priority c | c == '\x5c1' = 0 | c == '\x5c2' = 1 | c `inString` "\x5bc\x5c9" = 2 | otherwise = 3
foldPoints :: String -> String
foldPoints = map (\c -> if c == '\x5c8' then '\x5b0' else if c == '\x5c9' then '\x5bc' else c)
clusters :: String -> [String]
clusters [] = []
clusters (c:cs) = let (marks, rest) = span (not . letter) cs in (c:marks) : clusters rest
characters :: String -> Path -> Check ()
characters s = need (all (\c -> letter c || dependency c || other c) s) "unclassified Scripture character"
reduceForm :: String -> Path -> Check String
reduceForm s p = do
  characters s p
  let order (c:cs) | letter c = c : sortOn priority cs
      order part = part
  pure (concatMap order (clusters (filter (\c -> letter c || dependency c) s)))
rules :: String -> String
rules s = go False 0 (clusters s)
  where
    letters = filter letter s
    tetra = "יהוה" `isSuffixOf` letters
    go _ _ [] = []
    go previous index (part@(c:marks):rest)
      | letter c = let
          vocal = '\xfb1e' `elem` marks || (not tetra && (index == 0 || (index < length letters - 1 && (previous || '\x5bc' `elem` marks))))
          strong = if c `inString` "בגדכךפףת" then index > 0 && not previous else c `notInString` "ואה"
          mark x | x == '\x5b0' && vocal = '\x5c8' | x == '\x5bc' && strong = '\x5c9' | otherwise = x
        in c : map mark marks ++ go ('\x5b0' `elem` marks) (index+1) rest
      | otherwise = part ++ go previous index rest
    go previous index ([]:rest) = go previous index rest
validateForm :: Value -> Path -> Check String
validateForm value p = do
  form <- str value p
  reduced <- reduceForm form p
  need (case form of c:_ -> letter c && reduced == form; [] -> False) "invalid reduced form" p
  let predicted = rules (foldPoints form)
  need (predicted /= form) "redundant sidecar entry" p
  mapM_ (\(part, predictedPart) -> do
    need (length (filter (`inString` "\x5b0\x5c8") part) <= 1 && length (filter (`inString` "\x5bc\x5c9") part) <= 1) "duplicate shewa or dot" p
    need ('\x5c9' `notElem` predictedPart || '\x5c9' `elem` part || case part of c:_ -> c `inString` "בגדכךפףת"; [] -> False) "invalid generic dot" p) (zip (clusters form) (clusters predicted))
  pure form
tables :: Check (KM.KeyMap Value)
tables = case eitherDecode tablesJSON of
  Left err -> Left (SdsError "SDSError" (T.pack err) "tables")
  Right v -> obj v []
tableField :: T.Text -> Check Value
tableField name = tables >>= \t -> field t name []
template :: Value -> Path -> Check Template
template value p = do
  o <- obj value p
  need (all (`elem` ["tmpl_name","tmpl_params"]) (map K.toText (KM.keys o))) "unknown template field" p
  name <- T.replace "\"" "״" . T.pack <$> (field o "tmpl_name" p >>= (`str` p))
  policies <- tableField "templates" >>= (`obj` p)
  policy <- field policies name p >>= (`obj` p)
  params <- obj (maybe (Object KM.empty) id (KM.lookup "tmpl_params" o)) p
  required <- field policy "required" p >>= (`arr` p) >>= mapM (fmap T.pack . (`str` p))
  optional <- field policy "optional" p >>= (`arr` p) >>= mapM (fmap T.pack . (`str` p))
  need (all (\k -> KM.member (K.fromText k) params) required && all (`elem` (required ++ optional)) (map K.toText (KM.keys params))) "invalid template parameters" p
  role <- T.pack <$> (field policy "role" p >>= (`str` p))
  fields <- field policy "fields" p >>= (`arr` p) >>= mapM (fmap T.pack . (`str` p))
  pure (Template name role fields params (p ++ [Field "tmpl_params"]))
single :: Value -> Path -> Check Piece
single (Array a) p | V.length a == 1 = case V.toList a of [v] -> (\s -> Piece s (Just (p ++ [Index 0]))) <$> str v (p ++ [Index 0]); _ -> need False "expected single string" p >> pure (Piece "" Nothing)
single value p = (\s -> Piece s (Just p)) <$> str value p
param :: KM.KeyMap Value -> Path -> T.Text -> Check Piece
param params p k = field params k p >>= (\v -> single v (p ++ [Field k]))
qere :: KM.KeyMap Value -> Path -> Check (Piece,Piece)
qere params p = do
  plain@(Piece s _) <- param params p "2"
  bracket@(Piece b _) <- param params p "1"
  need (b == "[" ++ s ++ "]") "bracketed qere differs" p
  pure (plain,bracket)
special :: KM.KeyMap Value -> Path -> Check ([Piece],Piece)
special params p = do
  continuous@(Piece s _) <- param params p "2"
  interrupted <- field params "1" p
  let nodes = case interrupted of Array a -> zipWith (\i v -> (v,p ++ [Field "1",Index i])) [0..] (V.toList a); v -> [(v,p ++ [Field "1"])]
  pieces <- mapM piece nodes
  need (concatMap (\(Piece t _) -> t) pieces == s) "special-letter copies differ" p
  pure (pieces,continuous)
  where
    piece (String s, pp) = pure (Piece (T.unpack s) (Just pp))
    piece (node, pp) = do
      Template name _ _ child cp <- template node pp
      if name `elem` ["מ:אות-ג","מ:אות-ק","מ:אות תלויה"] then param child cp "1"
      else case name of
        "מ:לגרמיה-2" -> pure (Piece "\x5c0" Nothing)
        "מ:פסק" -> pure (Piece "\x2016" Nothing)
        _ -> need False "unknown special-letter content" pp >> pure (Piece "" Nothing)
validateTree :: Value -> Path -> Check ()
validateTree (String _) _ = Right ()
validateTree (Array a) p = mapM_ (\(i,v) -> validateTree v (p ++ [Index i])) (zip [0..] (V.toList a))
validateTree value p = do
  Template name _ _ params pp <- template value p
  when (name == "קרי ולא כתיב") (qere params pp >> pure ())
  when (name == "מ:אות-מיוחדת-במילה") (special params pp >> pure ())
  when (name == "מ:סילוק לפני געיה") $ do
    Piece text _ <- param params pp "1"
    Piece pos _ <- param params pp "2"
    let (before,after) = break (=='\x5bd') pos
        index = length before
        marks = map (length . filter (=='\x5bd')) (clusters text)
        at = case drop (index-1) marks of 1:_ -> True; _ -> False
    need (case text of c:_ -> letter c; [] -> False) "invalid silluq start" pp
    need (index > 0 && length (filter (=='\x5bd') pos) == 1 && not (null after) && filter (/='\x5bd') pos == filter letter text && all (\c -> letter c || silluqMark c) text) "invalid silluq position" pp
    need (all (<=1) marks && at && 1 `elem` drop index marks) "silluq scaffold disagrees" pp
  mapM_ (\(k,v) -> validateTree v (pp ++ [Field (K.toText k)])) (KM.toList params)
close :: Pending -> Walk -> (Pending,Walk)
close pending w = ([[]], w { atoms = reverse (filter (not . null) pending) ++ atoms w })
append :: String -> Path -> Pending -> Walk -> Check (Pending,Walk)
append s p pending w = do
  need (foldPoints s == s) "expected generic Scripture" p
  characters s p
  let go [] _ ps state = Right (ps,state)
      go remaining offset ps state = let (piece,rest) = break (`inString` " \x5be~") remaining
                                         ps' = if null piece then ps else map (++ [Fragment p offset piece]) ps
        in case rest of [] -> Right (ps',state); _:suffix -> let (ps'',state') = close ps' state in go suffix (offset + length piece + 1) ps'' state'
  go s 0 pending w
addAliases :: Piece -> Maybe Path -> Int -> Walk -> Walk
addAliases (Piece s (Just source)) (Just target) start w = w { aliases = foldr add (aliases w) (zip [0..] s) }
  where add (i,c) m = if point c then M.insertWith (++) (Address source i) [Address target (start+i)] m else m
addAliases _ _ _ w = w
walk :: Value -> Path -> Pending -> Walk -> Check (Pending,Walk)
walk (String "__") _ pending w = Right (pending,w)
walk (String "\x5c6__") _ pending w = Right (close pending w)
walk (String s) p pending w = append (T.unpack s) p pending w
walk (Array a) p pending w = foldM (\(ps,state) (i,v) -> walk v (p ++ [Index i]) ps state) (pending,w) (zip [0..] (V.toList a))
walk value p pending w = do
  Template _ role fields params pp <- template value p
  let walkField f ps state = field params f pp >>= \v -> walk v (pp ++ [Field f]) ps state
  case role of
    "copy" -> Right (pending,w)
    "boundary" -> Right (close pending w)
    "text" -> case fields of f:_ -> walkField f pending w; [] -> need False "missing Scripture field" pp >> Right (pending,w)
    "choice" -> do
      (suffixes,state) <- foldM (\(ss,state) f -> do (ps,next) <- walkField f pending state; pure (ss ++ ps,next)) ([],w) fields
      let identity = map (\(Fragment fp o _) -> Address fp o)
          unique = M.elems (M.fromList (map (\atom -> (identity atom,atom)) suffixes))
      pure (unique,state)
    "qere-only" -> do
      (plain@(Piece s source),Piece _ target) <- qere params pp
      state <- pure (addAliases plain target 1 w)
      case source of Just sp -> append s sp pending state; Nothing -> need False "missing qere path" pp >> Right (pending,state)
    "special-letter" -> do
      (pieces,Piece _ target) <- special params pp
      let (_,state) = foldl (\(offset,prior) piece@(Piece s _) -> (offset+length s,addAliases piece target offset prior)) (0,w) pieces
      walkField "1" pending state
    _ -> need False "unclassified template" pp >> Right (pending,w)
readEntries :: Value -> Check (M.Map Address String)
readEntries value = arr value [] >>= foldM add M.empty
  where
    add entries v = do
      e <- keys v ["path","offset","form"] []
      ps <- field e "path" [] >>= (`arr` [])
      p <- mapM step ps
      need (case p of Index 2:_:_ -> True; _ -> False) "invalid source address" p
      offset <- field e "offset" p >>= (`position` 0)
      let a = Address p offset
      need (M.notMember a entries) "duplicate address" p
      form <- field e "form" p >>= (`validateForm` p)
      pure (M.insert a form entries)
    step (String s) = Right (Field s)
    step v = Index <$> position v 0
markForm :: String -> String -> Check String
markForm s form = go (clusters s) (clusters form)
  where
    go [] [] = Right []
    go (part@(c:_):rest) selected | not (letter c) = (part ++) <$> go rest selected
    go (part:rest) (supplied:selected) = (map (\c -> if c=='\x5b0' && '\x5c8' `elem` supplied then '\x5c8' else if c=='\x5bc' && '\x5c9' `elem` supplied then '\x5c9' else c) part ++) <$> go rest selected
    go _ _ = need False "sidecar cluster alignment differs" [] >> Right []
voteAtom :: M.Map Address String -> (M.Map Address Char,S.Set Address) -> [Fragment] -> Check (M.Map Address Char,S.Set Address)
voteAtom entries (votes,seen) atom = do
  let text = concatMap (\(Fragment _ _ s) -> s) atom
      anchors = [Address p (offset+i) | Fragment p offset s <- atom, (i,c) <- zip [0..] s, letter c]
  case anchors of
    [] -> need (not (any point text)) "point outside Hebrew atom" [] >> pure (votes,seen)
    anchor:_ -> do
      (marked,seen') <- case M.lookup anchor entries of
        Nothing -> Right (rules text,seen)
        Just form -> do
          reduced <- reduceForm text []
          need (reduced == foldPoints form) "form mismatch" []
          marked <- markForm text form
          pure (marked,S.insert anchor seen)
      let sites = concatMap (\(Fragment p o s) -> zipWith (\i c -> (Address p (o+i),c)) [0..] s) atom
      votes' <- foldM (\m ((a,c),mark) -> if not (point c) then Right m else do
        need (maybe True (==mark) (M.lookup a m)) ("competing distinctions at " ++ show a) []
        pure (M.insert a mark m)) votes (zip sites marked)
      pure (votes',seen')
replace :: Value -> Path -> Int -> Char -> Check Value
replace (String s) [] offset mark = do
  let cs=T.unpack s
  need (offset < length cs) "replacement offset outside string" []
  pure (String (T.pack (take offset cs ++ [mark] ++ drop (offset+1) cs)))
replace (Array a) (Index i:rest) offset mark = case a V.!? i of
  Nothing -> need False "replacement index absent" [] >> Right Null
  Just child -> do result <- replace child rest offset mark; pure (Array (a V.// [(i,result)]))
replace (Object o) (Field k:rest) offset mark = do
  child <- field o k []
  result <- replace child rest offset mark
  pure (Object (KM.insert (K.fromText k) result o))
replace _ p _ _ = need False "invalid replacement path" p >> Right Null

-- Immutable Values can safely share immutable substructure.
applySds :: Value -> Value -> Either SdsError Value
applySds verse sidecar = do
  v <- keys verse ["book","chapter","verse","row"] []
  s <- keys sidecar ["schema","book","chapter","verse","entries"] []
  book <- field v "book" []
  books <- tableField "books" >>= (`arr` [])
  need (book `elem` books) "unknown SDS book" []
  mapM_ (\k -> field v k [] >>= (`position` 1) >> pure ()) ["chapter","verse"]
  schema <- field s "schema" []
  need (schema == String "mam-sheva-dagesh-sidecar-v2") "unknown sidecar schema" []
  mapM_ (\k -> do a <- field v k []; b <- field s k []; need (a==b) "sidecar identity differs" []) ["book","chapter","verse"]
  entries <- field s "entries" [] >>= readEntries
  row <- field v "row" []
  cells <- arr row []
  need (length cells==3) "row must contain three arrays" []
  mapM_ (\cell -> arr cell [] >> pure ()) cells
  validateTree row []
  scripture <- case cells of [_,_,e] -> Right e; _ -> need False "missing Scripture" [] >> Right Null
  (pending,state) <- walk scripture [Index 2] [[]] (Walk [] M.empty)
  let (_,finished) = close pending state
  (votes,seen) <- foldM (voteAtom entries) (M.empty,S.empty) (atoms finished)
  need (S.fromList (M.keys entries) `S.isSubsetOf` seen) "absent or ineligible address" []
  marked <- foldM (\value (a@(Address p offset),mark) ->
    if mark `notInString` "\x5c8\x5c9" then Right value else do
      direct <- replace value p offset mark
      foldM (\tree (Address ap ao) -> replace tree ap ao mark) direct (M.findWithDefault [] a (aliases finished))) row (M.toList votes)
  pure (Object (KM.insert "row" marked v))

inventory :: Either SdsError Value
inventory = do
  t <- tables
  let cs = [toJSON [toJSON (fromEnum c),toJSON (letter c),toJSON (dependency c),toJSON (other c),toJSON (silluqMark c),toJSON (priority c)] | c <- ['\0'..'\xfb1e'], letter c || dependency c || other c || silluqMark c]
  pure (Object (KM.insert "characters" (toJSON cs) t))
