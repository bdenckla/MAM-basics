/* SPDX-License-Identifier: GPL-3.0-only */
#ifndef MAM_SDS_H
#define MAM_SDS_H
#include "vendor/yyjson/yyjson.h"
#ifdef __cplusplus
extern "C" {
#endif
typedef enum { SDS_OK = 0, SDS_INPUT_ERROR, SDS_ALLOCATION_ERROR, SDS_IO_ERROR } sds_status;
/* Error text is caller-owned, valid until the next call writing this struct.
 * path is a bounded contextual description; truncation never changes status. */
typedef struct { char message[512]; char path[512]; } sds_error;
/* Inputs are borrowed/read-only. On success *out owns all strings and descendants;
 * free with yyjson_mut_doc_free. On every failure *out is NULL. out is required;
 * error may be NULL. The API is reentrant and has no mutable global state. */
sds_status sds_apply(const yyjson_val *verse, const yyjson_val *sidecar,
                     yyjson_mut_doc **out, sds_error *error);
yyjson_mut_doc *sds_inventory(void);
#ifdef __cplusplus
}
#endif
#endif
