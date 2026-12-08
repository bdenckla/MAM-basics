{-# LANGUAGE OverloadedStrings #-}
-- SPDX-License-Identifier: GPL-3.0-only
module Main (main) where
import Control.Monad (unless)
import Data.Aeson (Value(..), eitherDecode, encode, object, (.=))
import qualified Data.Aeson.KeyMap as KM
import qualified Data.ByteString.Lazy.Char8 as B
import qualified Data.ByteString.Char8 as Strict
import qualified Data.Set as S
import MAM.SDS (applySds, inventory, SdsError(..))
import System.Environment (getArgs)
import System.IO (isEOF, hFlush, stdout)

main :: IO ()
main = do
  args <- getArgs
  case args of
    ["--help"] -> putStrLn "SDS NDJSON: {verse:...,sidecar:...}; --inventory prints closed tables"
    ["--inventory"] -> either (fail . show) B.putStrLn (encode <$> inventory)
    [] -> stream
    _ -> fail "invalid arguments"
  where
    stream = do
      done <- isEOF
      unless done $ do
        line <- B.fromStrict <$> Strict.getLine
        request <- either fail pure (eitherDecode line)
        case request of
          Object r | S.fromList (KM.keys r) == S.fromList ["verse","sidecar"] ->
            case (KM.lookup "verse" r,KM.lookup "sidecar" r) of
              (Just v,Just s) -> do
                let result = case applySds v s of
                      Right value -> object ["ok" .= True,"result" .= value]
                      Left err -> object ["ok" .= False,"error" .= object ["kind" .= kind err,"message" .= message err,"path" .= path err]]
                B.putStrLn (encode result)
              _ -> fail "invalid transport envelope"
          _ -> fail "invalid transport envelope"
        hFlush stdout
        stream
