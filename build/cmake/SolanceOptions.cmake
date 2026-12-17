include_guard(GLOBAL)

# Gecko integration is opt-in and is not implemented in the layout phase.
option(
  SOLANCE_ENABLE_GECKO
  "Validate a pinned Gecko source overlay path. Does not build or link Gecko."
  OFF
)

set(
  SOLANCE_GECKO_SRC
  ""
  CACHE PATH "Path to a pinned mozilla-unified/mozilla-central checkout (external, not vendored)"
)

# Defaults for future C++ targets. Host tools and libraries use C++20 without
# compiler-specific extensions. Gecko-integrated code is compiled by mach.
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)
