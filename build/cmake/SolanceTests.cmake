include_guard(GLOBAL)

find_package(Python3 3.10 COMPONENTS Interpreter)

function(solance_add_scaffold_validation_test)
  if(NOT Python3_Interpreter_FOUND)
    message(WARNING
      "Solance: Python 3.10+ was not found. The scaffold validation test is not "
      "registered. Install Python or run tools/validators/validate_scaffold.py "
      "with an available interpreter."
    )
    return()
  endif()

  add_test(
    NAME solance.scaffold_validation
    COMMAND
      Python3::Interpreter
      "${PROJECT_SOURCE_DIR}/tools/validators/validate_scaffold.py"
      --root "${PROJECT_SOURCE_DIR}"
    WORKING_DIRECTORY "${PROJECT_SOURCE_DIR}"
  )
endfunction()
