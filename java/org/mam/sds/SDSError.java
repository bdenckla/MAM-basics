// SPDX-License-Identifier: GPL-3.0-only
package org.mam.sds;

/** A source verse or sidecar is incompatible with SDS. */
public final class SDSError extends IllegalArgumentException {
    private static final long serialVersionUID = 1L;
    public SDSError(String message) { super(message); }
}
