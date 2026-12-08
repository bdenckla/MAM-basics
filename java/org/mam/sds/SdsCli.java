// SPDX-License-Identifier: GPL-3.0-only
package org.mam.sds;

import com.google.gson.*;
import com.google.gson.stream.JsonReader;
import com.google.gson.stream.JsonToken;
import java.io.*;
import java.nio.charset.StandardCharsets;

public final class SdsCli {
    private SdsCli() {}
    private static void disturb(JsonElement node) {
        if (node.isJsonArray()) { for (var child:node.getAsJsonArray()) disturb(child); node.getAsJsonArray().add(JsonNull.INSTANCE); }
        if (node.isJsonObject()) { for (var child:node.getAsJsonObject().entrySet()) disturb(child.getValue()); node.getAsJsonObject().add("__ownership__",JsonNull.INSTANCE); }
    }
    public static void main(String[] args) throws IOException {
        var gson=new GsonBuilder().serializeNulls().disableHtmlEscaping().create();
        if (args.length==1 && args[0].equals("--inventory")) { System.out.println(gson.toJson(Sds.inventory())); return; }
        if (args.length==1 && args[0].equals("--help")) { System.out.println("SDS NDJSON: {verse:...,sidecar:...}; --inventory prints closed tables"); return; }
        if (args.length!=0) throw new IllegalArgumentException("invalid arguments");
        var in=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));
        var out=new PrintWriter(new OutputStreamWriter(System.out,StandardCharsets.UTF_8),true);
        String line;
        while ((line=in.readLine())!=null) {
            var reader=new JsonReader(new StringReader(line));
            reader.setStrictness(Strictness.STRICT);
            var request=JsonParser.parseReader(reader).getAsJsonObject();
            if (reader.peek()!=JsonToken.END_DOCUMENT) throw new IOException("trailing transport content");
            if (!request.keySet().equals(java.util.Set.of("verse","sidecar"))) throw new IOException("invalid transport envelope");
            var before=request.deepCopy(); var response=new JsonObject();
            try { var result=Sds.applySds(request.get("verse"),request.get("sidecar")); var detached=result.deepCopy(); disturb(result); if (!request.equals(before)) throw new AssertionError("input aliases result"); response.addProperty("ok",true); response.add("result",detached); }
            catch (SDSError error) { response.addProperty("ok",false); var e=new JsonObject(); e.addProperty("kind","SDSError"); e.addProperty("message",error.getMessage()); response.add("error",e); }
            if (!request.equals(before)) throw new AssertionError("input mutated"); out.println(gson.toJson(response));
        }
    }
}
