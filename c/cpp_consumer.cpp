// SPDX-License-Identifier: GPL-3.0-only
// Compile/link consumer, exercising the public C ABI and caller-owned lifetimes.
#include "sds.h"
#include <cstring>
int main() {
    const char *text="{\"book\":\"Genesis\",\"chapter\":1,\"verse\":1,\"row\":[[],[],[]]}";
    const char *bundle="{\"schema\":\"mam-sheva-dagesh-sidecar-v2\",\"book\":\"Genesis\",\"chapter\":1,\"verse\":1,\"entries\":[]}";
    yyjson_doc *v=yyjson_read(text,std::strlen(text),0), *s=yyjson_read(bundle,std::strlen(bundle),0);
    if (!v || !s) return 2;
    yyjson_mut_doc *output=nullptr; sds_error error{};
    sds_status status=sds_apply(yyjson_doc_get_root(v),yyjson_doc_get_root(s),&output,&error);
    yyjson_doc_free(v); yyjson_doc_free(s);
    bool ok=status==SDS_OK && output!=nullptr;
    yyjson_mut_doc_free(output); return ok ? 0 : 1;
}
