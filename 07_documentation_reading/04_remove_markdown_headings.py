import os
import sys

sys.path.append(os.getcwd())

from test_api.checks import run_test, format_err_msg, skip_test
# DO NOT CHANGE CODE ABOVE THIS LINE

def remove_mark_down_headings(markdown_heading):
    return markdown_heading.lstrip("#").strip()



    """
    This function will take a string and remove any markdown headings from it. Markdown headings are defined by the number of # symbols at the start of the string. 

    For example, "# Heading 1" is a level 1 heading, "## Heading 2" is a level 2 heading, and so on.

    Your function should remove all leading # symbols and any leading or trailing whitespace from the string.

    Use the built-in str.lstrip() method to remove the # symbols and str.strip() to remove any leading or trailing whitespace.
    """


@run_test
def test_remove_single_mark_down_headings():
    assert remove_mark_down_headings("# Title") == "Title", \
        format_err_msg("Title", remove_mark_down_headings("# Title"))


@run_test
def test_remove_multiple_mark_down_headings():
    assert remove_mark_down_headings("## Sub Heading") == "Sub Heading", \
        format_err_msg(
            "Sub Heading", remove_mark_down_headings("## Sub Heading"))

    assert remove_mark_down_headings("### level 3") == "level 3", \
        format_err_msg(
            "level 3", remove_mark_down_headings("### level 3"))


if __name__ == '__main__':
    test_remove_single_mark_down_headings()
    test_remove_multiple_mark_down_headings()
