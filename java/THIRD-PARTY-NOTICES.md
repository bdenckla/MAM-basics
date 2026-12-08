# Java SDS dependencies

SDS code is GPL-3.0-only. Gson 2.13.1 is a separate Apache-2.0 dependency;
[its unmodified license](LICENSE-gson.txt) accompanies this source. Upstream release:
`google/gson` commit `257bee9eff81889893ca02a6925aa1b620378e9e`.

The strict compiler also needs the annotations declared by Gson's POM:
`com.google.errorprone:error_prone_annotations:2.38.0`, Apache-2.0, a build-only
dependency. Both jars retain their upstream notices in cloud scratch. No jars or JDK
are redistributed in this checkout. The runtime needs only Gson, not the annotations.
