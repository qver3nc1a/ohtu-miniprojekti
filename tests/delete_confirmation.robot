*** Settings ***
Resource  resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser

*** Test Cases ***

deletion Confirmation Should Be Shown When Deleting Reference
    Go To  ${NEW_PAPER_URL}
    Fill Field  key  robot_deletion_test
    Fill Field  author  John Smith
    Fill Field  title  Robot deletion Test
    Fill Field  journal  Test Journal
    Fill Field  year  2020
    Click  css=button[value="paper"]

    Go To  ${HOME_URL}
    Click    css=section.reference-item:has(h3:has-text("Robot deletion Test")) button[value="delete"]
    Get Text    role=dialog[name="Vahvista poisto"]    *=    Haluatko jatkaa?

Reference Should Be deleted
    Go To  ${HOME_URL}
    Click    css=section.reference-item:has(h3:has-text("Robot deletion Test")) button[value="delete"]
    Click    role=dialog[name="Vahvista poisto"] >> button[class="button-danger"]
    Get Text  body  !=  Robot deletion Test

*** Keywords ***

Fill Field
    [Arguments]  ${field_name}  ${value}
    Fill Text  css=input[name="${field_name}"]  ${value}
