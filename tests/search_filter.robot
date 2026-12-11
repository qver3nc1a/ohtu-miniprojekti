*** Settings ***
Resource  resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser

*** Test Cases ***
Filter Dialog Opens
    Go To  ${HOME_URL}
    Click  css=button[id="filter-open"]
    Get Text    role=dialog[name="Suodatus"]    *=    Aakkosjärjestys

Empty Filter Should Return All References
    Go To  ${NEW_PAPER_URL}
    Fill Field  key  robot_filter_test
    Fill Field  author  Paper Smith
    Fill Field  title  Robot Filter Test Paper
    Fill Field  journal  Test Journal
    Fill Field  year  2020
    Click  css=button[value="paper"]

    Go To  ${NEW_BOOK_URL}
    Fill Field  key  robot_filter_test
    Fill Field  author  Book Smith
    Fill Field  title  Robot Filter Test Book
    Fill Field  year  2020
    Click  css=button[value="book"]

    Go To  ${HOME_URL}
    Click  css=button[id="filter-open"]
    
    Click  css=form button[form="filter-form"]

    Get Text  body  *=  Robot Filter Test Paper
    Get Text  body  *=  Robot Filter Test Book

Reference Should Be Found and filteredd With Search
    Go To  ${HOME_URL}
    Click  css=button[id="filter-open"]
    
    Fill Field  title  Robot Filter Test Paper
    Click  css=form button[form="filter-form"]

    Get Text  body  *=  Robot Filter Test Paper
    Get Text  body  !=  Robot Filter Test Book


Deselecting Book Doesnt Return Book
    Go To  ${HOME_URL}
    Click  css=button[id="filter-open"]
    
    Uncheck Checkbox  css=input[type="checkbox"][value="book"] 
    Click  css=form button[form="filter-form"]

    Get Text  body  *=  Robot Filter Test Paper
    Get Text  body  !=  Robot Filter Test Book

Ordering By Year Works Correctly
    ${sort_author}=    Evaluate    "RobotYear" + uuid.uuid4().hex    modules=uuid
    Go To  ${NEW_PAPER_URL}
    Fill Field  key  ${sort_author}_low
    Fill Field  author  ${sort_author}
    Fill Field  title  Zobot Filter Year Order Test Paper
    Fill Field  journal  Test Journal
    Fill Field  year  1
    Click  css=button[value="paper"]

    Go To  ${NEW_PAPER_URL}
    Fill Field  key  ${sort_author}_high
    Fill Field  author  ${sort_author}
    Fill Field  title  Abot Filter Year Order Test Paper
    Fill Field  journal  Test Journal
    Fill Field  year  2026
    Click  css=button[value="paper"]

    Go To  ${HOME_URL}
    Click  css=button[id="filter-open"]
    Fill Field  author  ${sort_author}
    Select Options By    css=#sort-field    value    year
    Select Options By    css=#numeric-order    value    small-big
    Click  css=form button[form="filter-form"]

    Get Element Count    css=section.reference-item    ==    2
    Get Text    xpath=(//section[@class="reference-item"])[1]//h3    *=    Zobot Filter Year Order Test Paper
    Get Text    xpath=(//section[@class="reference-item"])[2]//h3    *=    Abot Filter Year Order Test Paper

Ordering By Alphabet Works Correctly
    ${sort_author}=    Evaluate    "RobotAlphabet" + uuid.uuid4().hex    modules=uuid
    Go To  ${NEW_PAPER_URL}
    Fill Field  key  ${sort_author}_late
    Fill Field  author  ${sort_author}
    Fill Field  title  Zobot Filter Alphabet Order Test Paper
    Fill Field  journal  Test Journal
    Fill Field  year  2020
    Click  css=button[value="paper"]

    Go To  ${NEW_PAPER_URL}
    Fill Field  key  ${sort_author}_early
    Fill Field  author  ${sort_author}
    Fill Field  title  Abot Filter Alphabet Order Test Paper
    Fill Field  journal  Test Journal
    Fill Field  year  2026
    Click  css=button[value="paper"]

    Go To  ${HOME_URL}
    Click  css=button[id="filter-open"]
    Fill Field  author  ${sort_author}
    Select Options By    css=#sort-field    value    title
    Select Options By    css=#alphabet-order    value    A
    Click  css=form button[form="filter-form"]

    Get Element Count    css=section.reference-item    ==    2
    Get Text    xpath=(//section[@class="reference-item"])[1]//h3    *=    Abot Filter Alphabet Order Test Paper
    Get Text    xpath=(//section[@class="reference-item"])[2]//h3    *=    Zobot Filter Alphabet Order Test Paper


*** Keywords ***

Fill Field
    [Arguments]  ${field_name}  ${value}
    Fill Text  css=input[name="${field_name}"]  ${value}
