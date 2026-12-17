# API Documentation

These documents define planned contracts. No API in this directory is
implemented or exported by a built browser yet.

| API | Document | Audience |
| --- | --- | --- |
| Configuration API | [`configuration-api.md`](configuration-api.md) | Interface, extensions, developers, advanced users |
| Theme API | [`theme-api.md`](theme-api.md) | Theme authors, interface components, customisation tools |

Related APIs will be documented under `docs/extensions/` as they are designed:
extension manifests, custom Solance extension APIs, permission names and
distribution policy.

## Status of all APIs

- Names, paths and signatures are design contracts, not stable interfaces.
- Gecko WebExtensions APIs are owned by Mozilla and documented against the
  pinned Gecko revision. Solance does not redefine them.
- Custom Solance APIs must be documented here before implementation and must
  pass security review.
