from pathlib import Path

from pyttern.language_processors import LudiiProcessor

GAMES = Path(__file__).parent / "tests_files" / "parse"

TIC_TAC_TOE_END = "(end (if (is Line 3) (result Mover Win)))"


def text(node):
    return node.start.getInputStream().getText(node.start.start, node.stop.stop)


def find(pattern, game):
    processor = LudiiProcessor()
    pda = processor.create_pda(processor.generate_tree_from_code(pattern))
    code_tree = processor.generate_tree_from_file(GAMES / game)
    return [(text(node), bindings) for node, bindings in processor.find_matches(pda, code_tree)]


def test_wildcard_argument():
    assert find("(end (if ? (result Mover Win)))", "Tic-Tac-Toe.lud") == [(TIC_TAC_TOE_END, {})]


def test_wildcard_function_name():
    assert find("(end (if (? Line 3) (result Mover Win)))", "Tic-Tac-Toe.lud") == [(TIC_TAC_TOE_END, {})]


def test_no_match():
    assert find("(end (if ? (result Mover Loss)))", "Tic-Tac-Toe.lud") == []


def test_list_wildcard_zero_arguments():
    assert find("(end (if (is Line 3 ?*) (result Mover Win)))", "Tic-Tac-Toe.lud") == [(TIC_TAC_TOE_END, {})]


def test_list_wildcard_one_argument():
    assert find("(end (if (is Line 3 ?*) (result Mover Win)))", "Tic-Tac-Chess.lud") == [
        ("(end (if (is Line 3 Mover) (result Mover Win)))", {})
    ]


def test_list_wildcard_alone():
    assert find("(end (if (is ?*) (result ?*)))", "Tic-Tac-Toe.lud") == [(TIC_TAC_TOE_END, {})]


def test_list_wildcard_in_list():
    found = find("(end { ?* (if (is Line 3) ?) ?* })", "Yavalath.lud")
    assert len(found) == 1
    assert found[0][0].startswith("(end {") and "(if (is Line 3) (result Mover Loss))" in found[0][0]
