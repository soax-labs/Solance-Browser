include_guard(GLOBAL)

# Validate the external Gecko overlay contract.
#
# This function deliberately does not create an imported target, include path,
# or link dependency for Gecko. Mozilla does not provide a supported desktop
# embedding API or stable libxul ABI. The integrated browser is compiled inside
# a pinned Gecko source overlay with mach. CMake only builds Gecko-independent
# host tools and libraries.
function(solance_require_gecko_overlay)
  if(NOT SOLANCE_GECKO_SRC)
    message(FATAL_ERROR
      "SOLANCE_ENABLE_GECKO=ON requires -DSOLANCE_GECKO_SRC=<path to a pinned "
      "mozilla-unified checkout>. Gecko is not vendored in this repository. "
      "See docs/architecture/gecko-integration.md."
    )
  endif()

  get_filename_component(_solance_gecko_root "${SOLANCE_GECKO_SRC}" ABSOLUTE)

  foreach(_solance_required IN ITEMS "mach" "browser" "toolkit" "js/src")
    if(NOT EXISTS "${_solance_gecko_root}/${_solance_required}")
      message(FATAL_ERROR
        "Gecko overlay check failed: '${_solance_gecko_root}/${_solance_required}' "
        "is missing. Point SOLANCE_GECKO_SRC at a complete mozilla-unified "
        "checkout at the revision pinned by the project."
      )
    endif()
  endforeach()

  message(STATUS "Solance: Gecko overlay candidate found at ${_solance_gecko_root}.")
  message(STATUS
    "Solance: build the integrated product with mach after the overlay components "
    "are added. CMake does not link Gecko."
  )
endfunction()
