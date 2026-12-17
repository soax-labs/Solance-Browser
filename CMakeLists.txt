cmake_minimum_required(VERSION 3.28)

project(Solance
  VERSION 0.0.0
  DESCRIPTION "Privacy, ownership and freedom focused browser on Gecko (layout phase)"
  LANGUAGES NONE
)

list(APPEND CMAKE_MODULE_PATH "${CMAKE_CURRENT_SOURCE_DIR}/build/cmake")

include(SolanceOptions)
include(SolanceGecko)

# Discover a C++ compiler for future host targets. In the layout phase there are
# no compiled targets, so configuration can still succeed on a machine without
# a compiler and print a clear warning. Any real C++ target requires a compiler.
include(CheckLanguage)
check_language(CXX)
if(CMAKE_CXX_COMPILER)
  enable_language(CXX)
  message(STATUS "Solance: C++ compiler found; C++20 host targets may be added.")
else()
  message(WARNING
    "Solance: no C++ compiler was found. Configure-only checks continue, but "
    "host C++ targets cannot be built on this machine."
  )
endif()

# Gecko is not vendored and libxul is not a CMake link target. Enabling this
# option only validates that a pinned Gecko source overlay is present. The
# integrated product is built with Mozilla's mach build system once the
# overlay exists.
if(SOLANCE_ENABLE_GECKO)
  solance_require_gecko_overlay()
else()
  message(STATUS "Solance: Gecko integration disabled (SOLANCE_ENABLE_GECKO=OFF).")
endif()

include(CTest)
if(BUILD_TESTING)
  include(SolanceTests)
  solance_add_scaffold_validation_test()
endif()

# No browser executable or library target is defined in the layout phase.
# Module targets are added only with real source files and tests.
message(STATUS "Solance: layout-only foundation; no browser targets are defined.")
