<h3>That's just a small class project, meant to test the use of scripts in the terminal and reading and the saving files in python.
<br><i>May contain lots of errors.</i></h3>
<br>
All the text and comments are in french, but the code is in English. I don't know why.
<br>
Ask a number of time a random capital and country to know about.
<br><i><b> I do not think coming back on it.</b></i> (I think i may often take back this sentence)
<br> I've already implemented a lot of features and I think it's enough for a small project...
<br> It is possible to do  2 types of questions, on 4 settings, and a simple saving system is given for the used Countries.
<br> These Informations are to give to the program at it's launch. like : <code>'<b><i>python</i> capitales.py 2 1</b>'</code>
<br>-
<h3 align=center>The sign system :</h3>
<table align=center>
    <tr>
        <td><b><h4 align=center>Variable</h4></b></td>
        <td><b><h4 align=center>Entry Data Type</h4></b></td>
        <td><b><h4 align=center>Description</h4></b></td>
        <td><b><h4 align=center>Shortcut</h4></b></td>
    </tr>
    <tr>
        <td><b>Question number</b></td>
        <td><i>int</i></td>
        <td>Describe the number of questions to ask.</td>
        <td><b>/n:</b>(<i>number</i>)</td>
    </tr>
    <tr>
        <td><b>Question mode</b></td>
        <td><i>int</i></td>
        <td>Gives a choice between 2 type of questions in 4 modes by asking for : 
        <br>-<b>1</b>:a capital; -<b>2</b>:a country, -<b>3-4</b>:both(1/2basis or random) </td>
        <td><b>/m:</b>(<i>number</i>)</td>
    </tr>
    <tr>
        <td><b>Save mode</b></td>
        <td><i>int</i></td>
        <td>Gives a choice between 3 saving modes :
        <br>-<b>1</b>:Create a new file; -<b>2-3</b>:Using an existing(appending or wrinting) </td>
        <td><b>/sm:</b>(<i>number</i>)</td>
    </tr>
    <tr>
        <td>Save Type</td>
        <td><i>int</i></td>
        <td>-<b>1</b>: saves all the data; -<b>2</b>: saves wins; -<b>3</b>: saves losses </td>
        <td><b>/st:</b>(<i>number</i>)</td>
    </tr>
    <tr>
        <td><b>Origin File</b></td>
        <td><i>string</i></td>
        <td>Is the file where the questions will come from.</td>
        <td><b>/of:</b>(<i>file's Name</i>)</td>
    </tr>
    <tr>
        <td><b>Save File</b></td>
        <td><i>string</i></td>
        <td>Is the file were chosen data will be saved.(<i>by the saveType</i>)
            <br><i>The data in questions is (chosen) capital cities, to reuse the program on that.</i> </td>
        <td><b>/sf:</b>(<i>file's Name<i>)</td>
    </tr>
    <tr>
        <td><b>Specifications</b></td>
        <td><i>string</i></td>
        <td>The differents options that can be added :
        <br>-<b>'r'</b> : results show the resuslts of the test
        <br>-<b>'e'</b> : ephemeral, no questions on saving the data
        <br>-<b>'S'</b> : Save. Activate all  in default settings to save with no questions.</td>
        <td><b>/:</b>(<i>composition</i>)</td>
    </tr>
</table>
<br>In the system, the <b><i>unmarked</i></b> information will have less importance, 
<br> as the signed ones can be placed anywhere (as long there's spacing)
<br><br> Each data type is processed apart from another, 
<br>in example, <code><i><b>1 2 3</b></i></code> <br>equals <i><b><code>/sm:3 /m:2 /n:1</code></b></i>, <br>equals <i><b><code>2 /n:1 3</code></b></i>, <br>and <i><b><code>1 2 3 4 5</code></b></i> it <b>induce the end of the script</b> (too much of the same type : int).
<br> A data type does not affect another. Between types, order don't matter.
<br>
<br>I <b>have</b> implemented the save type. Also it is possible now to pass questions to tell the default response. 
<br>There may be <b>something</b> left to do but I will leave that way, for a moment.
