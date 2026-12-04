# The-Maya-Shortcut-Deck

# GitHub Respository 
Github URL: https://github.com/Xiaomi-Bread/The-Maya-Shortcut-Deck.git 

# Introduction

Hi, welcome to Maya Shortcut Deck!

My name is Alan, a senior at the University of Texas at Dallas! This is my final project for the course ANGM 3311: Scripting for Animation. 

# Statement of Purpose
As a modeler and taking many modeling classes. I wanted this project to help me and my fellow modelers, both beginner and experienced, have a much easier time when nativgating necessary tools in Maya. 

Inspirated from Stream Decks and TourBoxes. I wanted to create a graphical user interface (GUI) that a modeler can use during modeling. From my personal experience and asking modeling students and professors, we tend to struggle sometimes locating where the essentail tools are located. 

Those tools include but not limited to: 

    Append to Polygon
    Bevel
    Center Pivot
    Combine
    Freeze Transformations
    Insert Edge Loop
    Merge
    Mirror
    Multi-Cut

The REASON why we struggle locating is that Maya never has most of them pre-set with a shortcut key that a user can press on their keyboard to have quick access to them. Additionally, it is also diffcult to set them up to hwo you like them and memorize what each of your keys does what. 

So I thought to myself what if I can create a 3x3 GUI that does just that! A GUI that will sit in the corner of your screen and when you need to access these tools, all you have to do is click on them and the tools will be preformed or accessed.

This is for modelers of all experiences who uses Maya as it services as a quick shortcut tool to use when modelling. This saves times, instead of locating the tool on the top menu users can focus more of their modelling by simply clicking on the 3x3 Shortcut Deck. Additionally, saves actual trouble of buying an actual stream deck, which also makes this more portable. 

# Features/Tutorial

What is this Deck? 

Upon launch, users are greeted with a start like menu. In there users get to arragnment the tools around the 3x3 grid to what they desire. I added this just so that users can get more options (There is 9 buttons but actually 11 tools). Also so that the closer button can be used for the user's only used tools to make it more quicker and accessible for them. 

There also includes a reset button, if users ever wish what they have sent up wasn't it and they wanted to go by the default. There is also a save button for users when they liked their layout and wish to keep it when modelling in the featur (it will save your layout even if you accidentally click on the exit button)

After that you will launch the tool and there you will be able to use it! You will see that it is small enough to see it at the corner and to be less distracting when it is not been used. 

I also include a little helper, as the deck is being launched, the tools' names are shorten because of the size, but need not worry as when you hover your mouse over the button, you will see the full name of the tool. Additionally, the tools would not activated or be used if the user uses it incorrectly. Just to help the user, I made Maya's Script Editor (Very buttom right) to warn the user and also a message to guide them to how to use the tool. 

Now, These are the tools that are feature and usable with the shortcut deck: 

    Append to Polygon
    Bevel
    Center Pivot
    Combine"
    Freeze Transformations
    Insert Edge Loop
    Merge
    Mirror
    Multi-Cut
    Snap to Grid
    Edit delete by Type History


# How to set it up

Before a user can use the Shortcut Deck, they will need to set it up, please follow the below guidlines: 

1. Go into the URL provded at the beginning.
2. Clone the repositories into your own VS Code.
3. When VS Code is asking where you want to the codes. You MUST have it sent within the Maya script folder. eg. maya / scripts / (The Codes)

There is two ways to go on about this:

1. If you just wish to use the codes. Open the Maya Script editor at the bottom right hand corner. Make sure Python is select instead of MEL and type in: 

    ```import importlib
    import MayaShortCutTools
    import MayaShortCutDeckGUI

    importlib.reload(MayaShortCutTools)
    importlib.reload(MayaShortCutDeckGUI)

    shortcut_window = MayaShortCutDeckGUI.ShortCutDeckWindow()

    shortcut_window.show()```


If you wish to make it a costum shelf in Maya.


1. First go into Maya -> Windows -> Settings and Preferences -> Shelf Editors -> create a new shelf or edit an exisitng one -> Save all Shelves.

2. To Shelf Editor with the above step. Then go to your new or edited shelf and look to your right. You should see: Shelf controls.

3. Press the add button and you should get something called User scripts. Save all Shelves.

4. Now back into the main Maya screen you should see your shelf and a new icon with a "M" or your very own icon.

5. Right click and you should see a small menu -> click on edit and make sure you swich to Python instead of MEl and type in: 

    ```import importlib
    import MayaShortCutTools
    import MayaShortCutDeckGUI

    importlib.reload(MayaShortCutTools)
    importlib.reload(MayaShortCutDeckGUI)

    shortcut_window = MayaShortCutDeckGUI.ShortCutDeckWindow()

    shortcut_window.show()```


# Enjoy!

I hope you enjoy this and make use of the ShortCut Deck!