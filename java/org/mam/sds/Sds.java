// SPDX-License-Identifier: GPL-3.0-only
package org.mam.sds;

import com.google.gson.*;
import java.math.BigDecimal;
import java.util.*;

/** Source-v2 SDS. All offsets count Unicode code points; paths retain JSON kinds. */
public final class Sds {
    private Sds() {}
    public static final String SOURCE_SIDECAR_SCHEMA = "mam-sheva-dagesh-sidecar-v2";
    private static final JsonObject TABLES = JsonParser.parseString(Tables.JSON).getAsJsonObject();
    private static final Set<String> WRAPPERS = Set.of("מ:אות-ג", "מ:אות-ק", "מ:אות תלויה");
    private static final Map<String,String> PUNCTUATION = Map.of("מ:לגרמיה-2", "\u05c0", "מ:פסק", "\u2016");
    private record Address(List<Object> path, int offset) {}
    private record Fragment(List<Object> path, int offset, String text) {}
    private record Piece(String text, List<Object> path) {}
    private record Template(String name, JsonObject policy, JsonObject params, List<Object> path) {}

    private static void need(boolean ok, String message) { if (!ok) throw new SDSError(message); }
    private static boolean string(JsonElement v) { return v != null && v.isJsonPrimitive() && v.getAsJsonPrimitive().isString(); }
    private static boolean array(JsonElement v) { return v != null && v.isJsonArray(); }
    private static boolean object(JsonElement v) { return v != null && v.isJsonObject(); }
    private static void keys(JsonElement v, String... names) {
        need(object(v) && v.getAsJsonObject().keySet().equals(Set.of(names)), "unknown or missing fields");
    }
    private static boolean position(JsonElement v, int min) {
        if (v == null || !v.isJsonPrimitive() || !v.getAsJsonPrimitive().isNumber()) return false;
        try {
            BigDecimal n = v.getAsBigDecimal();
            return n.stripTrailingZeros().scale() <= 0 && n.compareTo(BigDecimal.valueOf(min)) >= 0 && n.compareTo(BigDecimal.valueOf(9007199254740991L)) <= 0;
        } catch (NumberFormatException error) { return false; }
    }
    private static List<Object> plus(List<Object> path, Object key) {
        var result = new ArrayList<>(path); result.add(key); return List.copyOf(result);
    }
    static boolean letter(int c) { return c >= 0x5d0 && c <= 0x5ea; }
    static boolean point(int c) { return c == 0x5b0 || c == 0x5bc; }
    static boolean dependency(int c) { return c >= 0x5b0 && c <= 0x5bd || c == 0x5c1 || c == 0x5c2 || c >= 0x5c7 && c <= 0x5c9 || c == 0xfb1e; }
    static boolean other(int c) { return c >= 0x591 && c <= 0x5af || c >= 0x5be && c <= 0x5c0 || c >= 0x5c3 && c <= 0x5c6 || c == 0x34f || c == 32 || c == 126; }
    static boolean silluqMark(int c) { return c >= 0x591 && c <= 0x5bd || c == 0x5bf || c == 0x5c1 || c == 0x5c2 || c == 0x5c4 || c == 0x5c5 || c >= 0x5c7 && c <= 0x5c9 || c == 0xfb1e; }
    static int priority(int c) { return c == 0x5c1 ? 0 : c == 0x5c2 ? 1 : c == 0x5bc || c == 0x5c9 ? 2 : 3; }
    private static String fold(String text) { return text.replace('\u05c8', '\u05b0').replace('\u05c9', '\u05bc'); }
    private static String text(List<Integer> chars) { var b = new StringBuilder(); chars.forEach(b::appendCodePoint); return b.toString(); }
    private static List<Integer> chars(String text) { return text.codePoints().boxed().toList(); }
    private static List<List<Integer>> clusters(String text) {
        List<List<Integer>> result = new ArrayList<>();
        text.codePoints().forEach(c -> { if (letter(c) || result.isEmpty()) result.add(new ArrayList<>()); result.getLast().add(c); });
        return result;
    }
    private static void characters(String text, Object path) {
        need(text.codePoints().allMatch(c -> letter(c) || dependency(c) || other(c)), "unclassified Scripture character at " + path);
    }
    private static String reduce(String text, Object path) {
        characters(text, path);
        var result = new StringBuilder();
        for (var part : clusters(text(text.codePoints().filter(c -> letter(c) || dependency(c)).boxed().toList()))) {
            if (letter(part.getFirst())) part.subList(1, part.size()).sort(Comparator.comparingInt(Sds::priority));
            result.append(text(part));
        }
        return result.toString();
    }
    private static String rules(String text) {
        var parts = clusters(text);
        String letters = text(parts.stream().map(p -> p.getFirst()).filter(Sds::letter).toList());
        boolean tetra = letters.endsWith("יהוה"), previous = false;
        int index = 0;
        var result = new StringBuilder();
        for (var part : parts) {
            int first = part.getFirst();
            if (!letter(first)) { result.append(text(part)); continue; }
            boolean vocal = part.contains(0xfb1e) || !tetra && (index == 0 || index < letters.length()-1 && (previous || part.contains(0x5bc)));
            boolean strong = "בגדכךפףת".indexOf(first) >= 0 ? index > 0 && !previous : "ואה".indexOf(first) < 0;
            previous = part.contains(0x5b0); index++;
            for (int c : part) result.appendCodePoint(c == 0x5b0 && vocal ? 0x5c8 : c == 0x5bc && strong ? 0x5c9 : c);
        }
        return result.toString();
    }
    private static void validateForm(JsonElement value, Object where) {
        need(string(value), "missing sidecar form at " + where);
        String form = value.getAsString();
        need(!form.isEmpty() && letter(form.codePointAt(0)) && reduce(form, where).equals(form), "invalid reduced form at " + where);
        String predicted = rules(fold(form));
        need(!form.equals(predicted), "redundant sidecar form at " + where);
        var predictedParts = clusters(predicted); var parts = clusters(form);
        for (int i=0; i<parts.size(); i++) {
            var p = parts.get(i);
            need(p.stream().filter(c -> c == 0x5b0 || c == 0x5c8).count() <= 1 && p.stream().filter(c -> c == 0x5bc || c == 0x5c9).count() <= 1, "duplicate shewa or dot at " + where);
            need(!predictedParts.get(i).contains(0x5c9) || p.contains(0x5c9) || "בגדכךפףת".indexOf(p.getFirst()) >= 0, "invalid generic dot at " + where);
        }
    }
    private static Template template(JsonElement node, List<Object> path) {
        need(object(node) && string(node.getAsJsonObject().get("tmpl_name")) && Set.of("tmpl_name", "tmpl_params").containsAll(node.getAsJsonObject().keySet()), "invalid template at " + path);
        var obj = node.getAsJsonObject(); String name = obj.get("tmpl_name").getAsString().replace('"', '״');
        JsonElement policyValue = TABLES.getAsJsonObject("templates").get(name);
        need(object(policyValue), "unknown template " + name + " at " + path);
        var policy = policyValue.getAsJsonObject();
        var paramsValue = obj.has("tmpl_params") ? obj.get("tmpl_params") : new JsonObject();
        need(object(paramsValue), "invalid template parameters at " + path);
        var params = paramsValue.getAsJsonObject(); Set<String> allowed = new HashSet<>();
        for (var key : policy.getAsJsonArray("required")) { need(params.has(key.getAsString()), "missing parameter at " + path); allowed.add(key.getAsString()); }
        policy.getAsJsonArray("optional").forEach(k -> allowed.add(k.getAsString()));
        need(allowed.containsAll(params.keySet()), "unknown parameter at " + path);
        return new Template(name, policy, params, plus(path, "tmpl_params"));
    }
    private static Piece single(JsonElement value, List<Object> path) {
        if (array(value) && value.getAsJsonArray().size() == 1) { value = value.getAsJsonArray().get(0); path = plus(path, 0); }
        need(string(value), "expected a single string at " + path); return new Piece(value.getAsString(), path);
    }
    private static List<Piece> qere(Template t) {
        var plain = single(t.params.get("2"), plus(t.path,"2")); var bracket = single(t.params.get("1"), plus(t.path,"1"));
        need(bracket.text.equals("["+plain.text+"]"), "bracketed qere differs at " + t.path); return List.of(plain,bracket);
    }
    private static List<Piece> special(Template t) {
        var interrupted = t.params.get("1"); List<Piece> pieces = new ArrayList<>();
        int count = array(interrupted) ? interrupted.getAsJsonArray().size() : 1;
        for (int i=0; i<count; i++) {
            var p = array(interrupted) ? plus(plus(t.path,"1"), i) : plus(t.path,"1");
            var node = array(interrupted) ? interrupted.getAsJsonArray().get(i) : interrupted;
            if (string(node)) pieces.add(new Piece(node.getAsString(),p));
            else {
                var child = template(node,p);
                if (WRAPPERS.contains(child.name)) pieces.add(single(child.params.get("1"),plus(child.path,"1")));
                else { need(PUNCTUATION.containsKey(child.name), "unknown special-letter content at " + p); pieces.add(new Piece(PUNCTUATION.get(child.name),null)); }
            }
        }
        var continuous = single(t.params.get("2"),plus(t.path,"2"));
        need(pieces.stream().map(Piece::text).reduce("", String::concat).equals(continuous.text), "special-letter copies differ at " + t.path);
        pieces.add(continuous); return pieces;
    }
    private static void validateTree(JsonElement node, List<Object> path) {
        if (string(node)) return;
        if (array(node)) { int i=0; for (var child : node.getAsJsonArray()) validateTree(child,plus(path,i++)); return; }
        var t = template(node,path);
        if (t.name.equals("קרי ולא כתיב")) qere(t);
        if (t.name.equals("מ:אות-מיוחדת-במילה")) special(t);
        if (t.name.equals("מ:סילוק לפני געיה")) {
            String text = single(t.params.get("1"),plus(t.path,"1")).text;
            var pos = chars(single(t.params.get("2"),plus(t.path,"2")).text);
            var letters = chars(text).stream().filter(Sds::letter).toList(); int index = pos.indexOf(0x5bd);
            need(!text.isEmpty() && letter(text.codePointAt(0)) && index > 0 && index == pos.lastIndexOf(0x5bd) && pos.stream().filter(c -> c != 0x5bd).toList().equals(letters) && text.codePoints().allMatch(c -> letter(c) || silluqMark(c)), "invalid silluq position at " + t.path);
            var marks = clusters(text).stream().map(p -> Collections.frequency(p,0x5bd)).toList();
            need(marks.stream().allMatch(n -> n <= 1) && marks.get(index-1)==1 && marks.subList(index,marks.size()).contains(1), "silluq scaffold disagrees at " + t.path);
        }
        for (var entry : t.params.entrySet()) validateTree(entry.getValue(),plus(t.path,entry.getKey()));
    }
    private static List<List<Fragment>> close(List<List<Fragment>> pending, List<List<Fragment>> atoms) {
        for (var atom : pending) if (!atom.isEmpty()) atoms.add(atom);
        return List.of(List.of());
    }
    private static List<List<Fragment>> append(String text, List<Object> path, List<List<Fragment>> pending, List<List<Fragment>> atoms) {
        need(fold(text).equals(text), "expected generic Scripture at " + path); characters(text,path);
        int[] cs = text.codePoints().toArray(); int start = 0;
        for (int offset=0; offset<=cs.length; offset++) {
            boolean boundary = offset<cs.length && (cs[offset]==32 || cs[offset]==0x5be || cs[offset]==126);
            if (!boundary && offset<cs.length) continue;
            if (offset>start) {
                var fragment = new Fragment(path,start,new String(cs,start,offset-start)); var next = new ArrayList<List<Fragment>>();
                for (var atom : pending) { var copy = new ArrayList<>(atom); copy.add(fragment); next.add(List.copyOf(copy)); } pending=next;
            }
            if (boundary) pending=close(pending,atoms); start=offset+1;
        }
        return pending;
    }
    private static void aliases(Map<Address,List<Address>> aliases, Piece source, List<Object> target, int start) {
        int[] cs=source.text.codePoints().toArray();
        for (int i=0; i<cs.length; i++) if (point(cs[i])) aliases.computeIfAbsent(new Address(source.path,i), k -> new ArrayList<>()).add(new Address(target,start+i));
    }
    private static List<List<Fragment>> walk(JsonElement node, List<Object> path, List<List<Fragment>> pending, List<List<Fragment>> atoms, Map<Address,List<Address>> aliases) {
        if (string(node)) { String s=node.getAsString(); if (s.equals("__")) return pending; if (s.equals("\u05c6__")) return close(pending,atoms); return append(s,path,pending,atoms); }
        if (array(node)) { int i=0; for (var child : node.getAsJsonArray()) pending=walk(child,plus(path,i++),pending,atoms,aliases); return pending; }
        var t=template(node,path); String role=t.policy.get("role").getAsString();
        switch (role) {
            case "copy": return pending;
            case "boundary": return close(pending,atoms);
            case "text": { String f=t.policy.getAsJsonArray("fields").get(0).getAsString(); return walk(t.params.get(f),plus(t.path,f),pending,atoms,aliases); }
            case "choice": {
                Map<List<Address>,List<Fragment>> suffixes=new LinkedHashMap<>();
                for (var f : t.policy.getAsJsonArray("fields")) for (var atom : walk(t.params.get(f.getAsString()),plus(t.path,f.getAsString()),pending,atoms,aliases)) suffixes.put(atom.stream().map(p -> new Address(p.path,p.offset)).toList(),atom);
                return new ArrayList<>(suffixes.values());
            }
            case "qere-only": { var copies=qere(t); aliases(aliases,copies.get(0),copies.get(1).path,1); return append(copies.get(0).text,copies.get(0).path,pending,atoms); }
            case "special-letter": {
                var pieces=special(t); var continuous=pieces.removeLast(); int offset=0;
                for (var p : pieces) { if (p.path!=null) aliases(aliases,p,continuous.path,offset); offset+=p.text.codePointCount(0,p.text.length()); }
                return walk(t.params.get("1"),plus(t.path,"1"),pending,atoms,aliases);
            }
            default: throw new SDSError("unclassified template at "+path);
        }
    }
    private static void replace(JsonElement row, Address a, int mark) {
        JsonElement parent=row; for (int i=0;i<a.path.size()-1;i++) parent=get(parent,a.path.get(i));
        Object key=a.path.getLast(); int[] cs=get(parent,key).getAsString().codePoints().toArray(); cs[a.offset]=mark;
        var value=new JsonPrimitive(new String(cs,0,cs.length)); if (key instanceof Integer i) parent.getAsJsonArray().set(i,value); else parent.getAsJsonObject().add((String)key,value);
    }
    private static JsonElement get(JsonElement node,Object key) { return key instanceof Integer i ? node.getAsJsonArray().get(i) : node.getAsJsonObject().get((String)key); }

    /** Return an independently owned marked copy; neither argument is modified. */
    public static JsonObject applySds(JsonElement verse, JsonElement sidecar) {
        keys(verse,"book","chapter","verse","row"); keys(sidecar,"schema","book","chapter","verse","entries");
        var v=verse.getAsJsonObject(); var s=sidecar.getAsJsonObject();
        need(string(v.get("book")) && TABLES.getAsJsonArray("books").contains(v.get("book")) && position(v.get("chapter"),1) && position(v.get("verse"),1), "invalid verse identity");
        need(string(s.get("schema")) && s.get("schema").getAsString().equals(SOURCE_SIDECAR_SCHEMA),"unknown sidecar schema");
        for (String k : List.of("book","chapter","verse")) need(v.get(k).equals(s.get(k)) && (k.equals("book") ? string(s.get(k)) : position(s.get(k),1)),"sidecar identity differs");
        need(array(s.get("entries")),"entries must be an array"); Map<Address,String> entries=new LinkedHashMap<>();
        for (var e : s.getAsJsonArray("entries")) {
            keys(e,"path","offset","form"); var o=e.getAsJsonObject(); need(array(o.get("path")) && o.getAsJsonArray("path").size()>=2 && position(o.get("offset"),0),"invalid address");
            List<Object> p=new ArrayList<>();
            for (var k : o.getAsJsonArray("path")) { need(string(k) || position(k,0),"invalid path component"); if (string(k)) p.add(k.getAsString()); else { need(k.getAsBigDecimal().compareTo(BigDecimal.valueOf(Integer.MAX_VALUE))<=0,"absent path index"); p.add(k.getAsInt()); } }
            need(p.getFirst().equals(2),"path must start at Scripture");
            need(o.get("offset").getAsBigDecimal().compareTo(BigDecimal.valueOf(Integer.MAX_VALUE))<=0,"absent offset");
            var address=new Address(List.copyOf(p),o.get("offset").getAsInt()); need(!entries.containsKey(address),"duplicate address"); validateForm(o.get("form"),address); entries.put(address,o.get("form").getAsString());
        }
        var row=v.get("row"); need(array(row) && row.getAsJsonArray().size()==3,"row must contain three arrays"); for (var cell : row.getAsJsonArray()) need(array(cell),"row cell must be an array");
        validateTree(row,List.of()); List<List<Fragment>> atoms=new ArrayList<>(); Map<Address,List<Address>> aliases=new HashMap<>();
        close(walk(row.getAsJsonArray().get(2),List.of(2),List.of(List.of()),atoms,aliases),atoms);
        Map<Address,Integer> votes=new LinkedHashMap<>(); Set<Address> seen=new HashSet<>();
        for (var atom : atoms) {
            String text=atom.stream().map(Fragment::text).reduce("",String::concat); Fragment anchor=atom.stream().filter(f -> f.text.codePoints().anyMatch(Sds::letter)).findFirst().orElse(null);
            if (anchor==null) { need(text.codePoints().noneMatch(Sds::point),"point outside Hebrew atom"); continue; }
            int start=0; for (int c : anchor.text.codePoints().toArray()) { if (letter(c)) break; start++; }
            var where=new Address(anchor.path,anchor.offset+start); String form=entries.get(where); String marked;
            if (form==null) marked=rules(text);
            else {
                seen.add(where); need(reduce(text,where).equals(fold(form)),"form mismatch at "+where); var selected=clusters(form); int index=0; var b=new StringBuilder();
                for (var part : clusters(text)) {
                    if (!letter(part.getFirst())) { b.append(text(part)); continue; } var supplied=selected.get(index++);
                    for (int c : part) b.appendCodePoint(c==0x5b0 && supplied.contains(0x5c8) ? 0x5c8 : c==0x5bc && supplied.contains(0x5c9) ? 0x5c9 : c);
                } marked=b.toString();
            }
            int cursor=0; int[] cs=marked.codePoints().toArray();
            for (var f : atom) { int[] source=f.text.codePoints().toArray(); for (int i=0;i<source.length;i++) if (point(source[i])) { var key=new Address(f.path,f.offset+i); int mark=cs[cursor+i]; need(!votes.containsKey(key) || votes.get(key)==mark,"competing distinctions at "+key); votes.put(key,mark); } cursor+=source.length; }
        }
        need(seen.containsAll(entries.keySet()),"absent or ineligible sidecar address"); var result=v.deepCopy();
        for (var vote : votes.entrySet()) if (vote.getValue()==0x5c8 || vote.getValue()==0x5c9) { replace(result.get("row"),vote.getKey(),vote.getValue()); for (var a : aliases.getOrDefault(vote.getKey(),List.of())) replace(result.get("row"),a,vote.getValue()); }
        return result;
    }
    public static JsonObject inventory() {
        var result=TABLES.deepCopy(); var cs=new JsonArray();
        for (int c=0;c<=0xfb1e;c++) if (letter(c)||dependency(c)||other(c)||silluqMark(c)) { var a=new JsonArray(); a.add(c); a.add(letter(c)); a.add(dependency(c)); a.add(other(c)); a.add(silluqMark(c)); a.add(priority(c)); cs.add(a); }
        result.add("characters",cs); return result;
    }
}
