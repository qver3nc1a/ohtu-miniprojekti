
*** Settings ***
Resource  resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser

*** Test Cases ***

Paper Should Be Saved With Tags
    Go To  ${NEW_PAPER_URL}
    Fill Field  key  robot_paper_tag_test
    Fill Field  author  John Smith
    Fill Field  title  Robot Paper Tag Test
    Fill Field  journal  Test Journal
    Fill Field  year  2020
    Fill Field  tag_names  paper_testing, test
    Click  css=button[value="paper"]

    Go To  ${HOME_URL}
    Fill Field  search  paper_testing
    Click  css=form button[type="submit"]

    Get Text  body  *=  Robot Paper Tag Test
    Get Text  body  *=  paper_testing
    Get Text  body  *=  test


Book Should Be Saved With Tags
    Go To  ${NEW_BOOK_URL}
    Fill Field  key  robot_book_tag_test
    Fill Field  author  Jane Smith
    Fill Field  title  Robot Book Tag Test
    Fill Field  publisher  Test Publisher
    Fill Field  address  Test Address
    Fill Field  year  2020
    Fill Field  tag_names  book_testing
    Click  css=button[value="book"]

    Go To  ${HOME_URL}
    Fill Field  search  book_testing
    Click  css=form button[type="submit"]

    Get Text  body  *=  Robot Book Tag Test
    Get Text  body  *=  book_testing


Conference Should Be Saved With Tags
    Go To  ${NEW_CONFERENCE_URL}
    Fill Field  key  robot_conference_tag_test
    Fill Field  author  Jim Smith
    Fill Field  title  Robot Conference Tag Test
    Fill Field  booktitle  Test Booktitle
    Fill Field  year  2020
    Fill Field  tag_names  conference_testing, testing
    Click  css=button[value="conference"]

    Go To  ${HOME_URL}
    Fill Field  search  conference_testing
    Click  css=form button[type="submit"]

    Get Text  body  *=  Robot Conference Tag Test
    Get Text  body  *=  conference_testing



*** Keywords ***

Fill Field
    [Arguments]  ${field_name}  ${value}
    Fill Text  css=input[name="${field_name}"]  ${value}
