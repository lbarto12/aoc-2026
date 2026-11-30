cmake_minimum_required(VERSION 3.16)
project(aoc LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

include(FetchContent)
FetchContent_Declare(aoclib
    GIT_REPOSITORY https://github.com/lbarto12/aoclib.git
    GIT_TAG main
)
FetchContent_MakeAvailable(aoclib)

file(GLOB DAY_MAINS CONFIGURE_DEPENDS RELATIVE ${CMAKE_CURRENT_SOURCE_DIR} days/day_*/p*/main.cpp)

foreach(main ${DAY_MAINS})
    string(REGEX REPLACE "^days/(day_[^/]+)/(p[^/]+)/main.cpp$" "\\1_\\2" target ${main})
    add_executable(${target} ${main})
    target_link_libraries(${target} PRIVATE aoclib)
    get_filename_component(part_dir ${main} DIRECTORY)
    target_compile_definitions(${target} PRIVATE IN_PATH="${CMAKE_CURRENT_SOURCE_DIR}/${part_dir}/in.txt")
endforeach()
