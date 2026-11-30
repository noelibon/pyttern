import os

import pytest

from pyttern.language_processors import LudiiProcessor

PATTERN_NAME = "pattern.lut"
TESTS_DIR = os.path.join(os.path.dirname(__file__), "tests_files_luttern")


def discover_dir(directory):
    for root, _, files in os.walk(directory):
        if PATTERN_NAME not in files:
            continue
        pattern_path = os.path.join(root, PATTERN_NAME)
        for file in sorted(files):
            if file == PATTERN_NAME:
                continue
            if file.startswith("ok"):
                should_match = True
            elif file.startswith("ko"):
                should_match = False
            else:
                raise Exception(f"File does not respect format (should be a pattern.lut or start with ko or ok) : {file}")
            code_path = os.path.join(root, file)
            yield pytest.param(pattern_path, code_path, should_match, id=os.path.relpath(code_path, directory))


def matches(pattern_path, code_path):
    processor = LudiiProcessor()
    pda = processor.create_pda(processor.generate_tree_from_file(pattern_path))
    return len(processor.find_matches(pda, processor.generate_tree_from_file(code_path))) > 0


@pytest.mark.parametrize("pattern_path, code_path, should_match", list(discover_dir(TESTS_DIR)))
def test_all_in_folder(pattern_path, code_path, should_match):
    assert matches(pattern_path, code_path) == should_match
