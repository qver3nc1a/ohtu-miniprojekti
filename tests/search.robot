
*** Settings ***
Resource  resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser

*** Test Cases ***

Reference Should Be Found With Search
    Go To  ${NEW_PAPER_URL}
    Fill Field  key  robot_search_test
    Fill Field  author  John Smith
    Fill Field  title  Robot Search Test
    Fill Field  journal  Test Journal
    Fill Field  year  2020
    Click  css=button[type="submit"]

    Go To  ${HOME_URL}
    Fill Field  search  Robot Search Test
    Click  css=form button[type="submit"]

    Get Text  body  *=  Robot Search Test

*** Keywords ***

Fill Field
    [Arguments]  ${field_name}  ${value}
    Fill Text  css=input[name="${field_name}"]  ${value}
