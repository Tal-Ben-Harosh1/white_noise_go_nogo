#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2026.2.5),
    on December 04, 2026, at 11:33
If you publish work using this script the most relevant publication is:

    Peirce J, Gray JR, Simpson S, MacAskill M, Höchenberger R, Sogo H, Kastman E, Lindeløv JK. (2019) 
        PsychoPy2: Experiments in behavior made easy Behav Res 51: 195. 
        https://doi.org/10.3758/s13428-018-01193-y

"""

# --- Import packages ---
from psychopy import locale_setup
from psychopy import prefs
from psychopy import plugins
plugins.activatePlugins()
from psychopy import sound, gui, visual, core, data, event, logging, clock, colors, layout, hardware
from psychopy.tools import environmenttools
from psychopy.constants import (
    NOT_STARTED, STARTED, PLAYING, PAUSED, STOPPED, STOPPING, FINISHED, PRESSED, 
    RELEASED, FOREVER, priority
)

import numpy as np  # whole numpy lib is available, prepend 'np.'
from numpy import (sin, cos, tan, log, log10, pi, average,
                   sqrt, std, deg2rad, rad2deg, linspace, asarray)
from numpy.random import random, randint, normal, shuffle, choice as randchoice
import os  # handy system and path functions
import sys  # to get file system encoding

from psychopy.hardware import keyboard
import psychopy.hardware.speaker

# --- Setup global variables (available in all functions) ---
# create a device manager to handle hardware (keyboards, mice, mirophones, speakers, etc.)
deviceManager = hardware.DeviceManager()
# ensure that relative paths start from the same directory as this script
_thisDir = os.path.dirname(os.path.abspath(__file__))
# store info about the experiment session
psychopyVersion = '2026.2.5'
expName = 'go-on-go-wn'  # from the Builder filename that created this script
expVersion = ''
# a list of functions to run when the experiment ends (starts off blank)
runAtExit = []
# information about this experiment
expInfo = {
    'participant': '',
    'session': '001',
    'gender': ['male','female'],
    'order': ['45','65'],
    'date|hid': data.getDateStr(),
    'expName|hid': expName,
    'expVersion|hid': expVersion,
    'psychopyVersion|hid': psychopyVersion,
}

# --- Define some variables which will change depending on pilot mode ---
'''
To run in pilot mode, either use the run/pilot toggle in Builder, Coder and Runner, 
or run the experiment with `--pilot` as an argument. To change what pilot 
#mode does, check out the 'Pilot mode' tab in preferences.
'''
# work out from system args whether we are running in pilot mode
PILOTING = core.setPilotModeFromArgs()
# start off with values from experiment settings
_fullScr = True
_winSize = (1024, 768)
# if in pilot mode, apply overrides according to preferences
if PILOTING:
    # force windowed mode
    if prefs.piloting['forceWindowed']:
        _fullScr = False
        # set window size
        _winSize = prefs.piloting['forcedWindowSize']
    # replace default participant ID
    if prefs.piloting['replaceParticipantID']:
        expInfo['participant'] = 'pilot'

def showExpInfoDlg(expInfo):
    """
    Show participant info dialog.
    Parameters
    ==========
    expInfo : dict
        Information about this experiment.
    
    Returns
    ==========
    dict
        Information about this experiment.
    """
    # show participant info dialog
    dlg = gui.DlgFromDict(
        dictionary=expInfo, sortKeys=False, title=expName, alwaysOnTop=True
    )
    if dlg.OK == False:
        core.quit()  # user pressed cancel
    # return expInfo
    return expInfo


def setupData(expInfo, dataDir=None):
    """
    Make an ExperimentHandler to handle trials and saving.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    dataDir : Path, str or None
        Folder to save the data to, leave as None to create a folder in the current directory.    
    Returns
    ==========
    psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    # remove dialog-specific syntax from expInfo
    for key, val in expInfo.copy().items():
        newKey, _ = data.utils.parsePipeSyntax(key)
        expInfo[newKey] = expInfo.pop(key)
    
    # data file name stem = absolute path + name; later add .psyexp, .csv, .log, etc
    if dataDir is None:
        dataDir = _thisDir
    filename = 'data/' + expInfo['participant'] + '_' + expName + '_' + expInfo['date']
    # make sure filename is relative to dataDir
    if os.path.isabs(filename):
        dataDir = os.path.commonprefix([dataDir, filename])
        filename = os.path.relpath(filename, dataDir)
    
    # an ExperimentHandler isn't essential but helps with data saving
    thisExp = data.ExperimentHandler(
        name=expName, version=expVersion,
        extraInfo=expInfo, runtimeInfo=None,
        originPath='C:\\Users\\talb\\Desktop\\experiment_white_noise\\actual_experiment\\go-on-go-wn_lastrun.py',
        savePickle=True, saveWideText=True,
        dataFileName=dataDir + os.sep + filename, sortColumns='time'
    )
    # store pilot mode in data file
    thisExp.addData('piloting', PILOTING, priority=priority.LOW)
    thisExp.setPriority('thisRow.t', priority.CRITICAL)
    thisExp.setPriority('expName', priority.LOW)
    # return experiment handler
    return thisExp


def setupLogging(filename):
    """
    Setup a log file and tell it what level to log at.
    
    Parameters
    ==========
    filename : str or pathlib.Path
        Filename to save log file and data files as, doesn't need an extension.
    
    Returns
    ==========
    psychopy.logging.LogFile
        Text stream to receive inputs from the logging system.
    """
    # set how much information should be printed to the console / app
    if PILOTING:
        logging.console.setLevel(
            prefs.piloting['pilotConsoleLoggingLevel']
        )
    else:
        logging.console.setLevel('warning')
    # save a log file for detail verbose info
    logFile = logging.LogFile(filename+'.log')
    if PILOTING:
        logFile.setLevel(
            prefs.piloting['pilotLoggingLevel']
        )
    else:
        logFile.setLevel(
            logging.getLevel('info')
        )
    
    return logFile


def setupWindow(expInfo=None, win=None):
    """
    Setup the Window
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    win : psychopy.visual.Window
        Window to setup - leave as None to create a new window.
    
    Returns
    ==========
    psychopy.visual.Window
        Window in which to run this experiment.
    """
    if PILOTING:
        logging.debug('Fullscreen settings ignored as running in pilot mode.')
    
    if win is None:
        # if not given a window to setup, make one
        win = visual.Window(
            size=_winSize, fullscr=_fullScr, screen=0,
            winType='pyglet', allowGUI=False, allowStencil=False,
            monitor='testMonitor', color=(0.0000, 0.0000, 0.2431), colorSpace='rgb',
            backgroundImage='', backgroundFit='fill',
            blendMode='avg', useFBO=True,
            units='height',
            checkTiming=False  # we're going to do this ourselves in a moment
        )
    else:
        # if we have a window, just set the attributes which are safe to set
        win.color = (0.0000, 0.0000, 0.2431)
        win.colorSpace = 'rgb'
        win.backgroundImage = ''
        win.backgroundFit = 'fill'
        win.units = 'height'
    if expInfo is not None:
        # get/measure frame rate if not already in expInfo
        if win._monitorFrameRate is None:
            win._monitorFrameRate = win.getActualFrameRate(infoMsg='Attempting to measure frame rate of screen, please wait...')
        expInfo['frameRate'] = win._monitorFrameRate
    win.hideMessage()
    if PILOTING:
        # show a visual indicator if we're in piloting mode
        if prefs.piloting['showPilotingIndicator']:
            win.showPilotingIndicator()
        # always show the mouse in piloting mode
        if prefs.piloting['forceMouseVisible']:
            win.mouseVisible = True
    
    return win


def setupDevices(expInfo, thisExp, win):
    """
    Setup whatever devices are available (mouse, keyboard, speaker, eyetracker, etc.) and add them to 
    the device manager (deviceManager)
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window in which to run this experiment.
    Returns
    ==========
    bool
        True if completed successfully.
    """
    # --- Setup input devices ---
    ioConfig = {}
    ioSession = ioServer = eyetracker = None
    
    # store ioServer object in the device manager
    deviceManager.ioServer = ioServer
    
    # create a default keyboard (e.g. to check for escape)
    if deviceManager.getDevice('defaultKeyboard') is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='ptb'
        )
    # initialize 'Jabra'
    deviceManager.addDevice(
        deviceName='Jabra',
        deviceClass='psychopy.hardware.speaker.SpeakerDevice',
        index='Headset Earphone (Jabra Evolve 65)',
        resample=True,
        latencyClass=1,
    )
    # return True if completed successfully
    return True

def pauseExperiment(thisExp, win=None, timers=[], currentRoutine=None):
    """
    Pause this experiment, preventing the flow from advancing to the next routine until resumed.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    timers : list, tuple
        List of timers to reset once pausing is finished.
    currentRoutine : psychopy.data.Routine
        Current Routine we are in at time of pausing, if any. This object tells PsychoPy what Components to pause/play/dispatch.
    """
    # if we are not paused, do nothing
    if thisExp.status != PAUSED:
        return
    
    # start a timer to figure out how long we're paused for
    pauseTimer = core.Clock()
    # pause any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.pause()
    # make sure we have a keyboard
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        defaultKeyboard = deviceManager.addKeyboard(
            deviceClass='keyboard',
            deviceName='defaultKeyboard',
            backend='PsychToolbox',
        )
    # run a while loop while we wait to unpause
    while thisExp.status == PAUSED:
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=['escape']):
            endExperiment(thisExp, win=win)
        # dispatch messages on response components
        if currentRoutine is not None:
            for comp in currentRoutine.getDispatchComponents():
                comp.device.dispatchMessages()
        # sleep 1ms so other threads can execute
        clock.time.sleep(0.001)
    # if stop was requested while paused, quit
    if thisExp.status == FINISHED:
        endExperiment(thisExp, win=win)
    # resume any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.play()
    # reset any timers
    for timer in timers:
        timer.addTime(-pauseTimer.getTime())


def run(expInfo, thisExp, win, globalClock=None, thisSession=None):
    """
    Run the experiment flow.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    psychopy.visual.Window
        Window in which to run this experiment.
    globalClock : psychopy.core.clock.Clock or None
        Clock to get global time from - supply None to make a new one.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    # mark experiment as started
    thisExp.status = STARTED
    # update experiment info
    expInfo['date'] = data.getDateStr()
    expInfo['expName'] = expName
    expInfo['expVersion'] = expVersion
    expInfo['psychopyVersion'] = psychopyVersion
    # make sure window is set to foreground to prevent losing focus
    win.winHandle.activate()
    # make sure variables created by exec are available globally
    exec = environmenttools.setExecEnvironment(globals())
    # get device handles from dict of input devices
    ioServer = deviceManager.ioServer
    # get/create a default keyboard (e.g. to check for escape)
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='PsychToolbox'
        )
    eyetracker = deviceManager.getDevice('eyetracker')
    # make sure we're running in the directory for this experiment
    os.chdir(_thisDir)
    # get filename from ExperimentHandler for convenience
    filename = thisExp.dataFileName
    frameTolerance = 0.001  # how close to onset before 'same' frame
    endExpNow = False  # flag for 'escape' or other condition => quit the exp
    # get frame duration from frame rate in expInfo
    if 'frameRate' in expInfo and expInfo['frameRate'] is not None:
        frameDur = 1.0 / round(expInfo['frameRate'])
    else:
        frameDur = 1.0 / 60.0  # could not measure, so guess
    
    # Start Code - component code to be run after the window creation
    
    # --- Initialize components for Routine "trial" ---
    intro_text = visual.TextStim(win=win, name='intro_text',
        text='Welcome! \n\nPress SPACE to continue',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.09, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    space_to_begin_practice = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    # Run 'Begin Experiment' code from code
    from psychopy import sound
    
    if expInfo['order'] == '45':
        noise1_file = 'white_noise_45dB.wav'
        noise2_file = 'white_noise_65dB.wav'
        block1_dB = 45
        block2_dB = 65
    else:
        noise1_file = 'white_noise_65dB.wav'
        noise2_file = 'white_noise_45dB.wav'
        block1_dB = 65
        block2_dB = 45
        
    # טעינה מראש כדי שלא יהיה עיכוב בתחילת הבלוקים
    noise1 = sound.Sound(noise1_file, volume=1)
    noise2 = sound.Sound(noise2_file, volume=1)
    
    # --- Initialize components for Routine "instructions" ---
    instructions_image = visual.ImageStim(
        win=win,
        name='instructions_image', 
        image='instructions_image.jpg', mask=None, anchor='center',
        ori=0.0, pos=(0, 0), draggable=False, size=(1.6, 0.9),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=0.0)
    end_instructions = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "countdown" ---
    countdown_text = visual.TextStim(win=win, name='countdown_text',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.2, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "little_break" ---
    text_4 = visual.TextStim(win=win, name='text_4',
        text='+',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "practice_run" ---
    practice_xo = visual.TextStim(win=win, name='practice_xo',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.35, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    press_practice = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    fixation_p = visual.TextStim(win=win, name='fixation_p',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    
    # --- Initialize components for Routine "feedback" ---
    feedback_text = visual.TextStim(win=win, name='feedback_text',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    fix = visual.TextStim(win=win, name='fix',
        text='+',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    
    # --- Initialize components for Routine "little_break_before_start" ---
    before_1_text = visual.TextStim(win=win, name='before_1_text',
        text='Practice run is over.\nIf you have any questions, \nfeel free to ask.\n\nYou will not get \nfeedback (correct/wrong press) from now on.',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.075, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "press_to_begin_1" ---
    text = visual.TextStim(win=win, name='text',
        text='Ready to begin!\n\nPress SPACE to start.',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.09, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    space_to_begin_1 = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "countdown" ---
    countdown_text = visual.TextStim(win=win, name='countdown_text',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.2, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "first_int1" ---
    text_5 = visual.TextStim(win=win, name='text_5',
        text='+',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    
    # --- Initialize components for Routine "block1" ---
    block1_XO = visual.TextStim(win=win, name='block1_XO',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.35, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    press_block_1 = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    fixation1 = visual.TextStim(win=win, name='fixation1',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    
    # --- Initialize components for Routine "break_between_db_change" ---
    break_between = visual.TextStim(win=win, name='break_between',
        text='First part done. \nThere will now be a short break.\n',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.09, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    
    # --- Initialize components for Routine "press__to_cont" ---
    text_2 = visual.TextStim(win=win, name='text_2',
        text='To continue to the next part,\nPlease press SPACE',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.09, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    space_to_begin_2 = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "countdown" ---
    countdown_text = visual.TextStim(win=win, name='countdown_text',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.2, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "first_int2" ---
    text_7 = visual.TextStim(win=win, name='text_7',
        text='+',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    
    # --- Initialize components for Routine "block2" ---
    block2_XO = visual.TextStim(win=win, name='block2_XO',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.35, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    press_block_2 = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    fixation2 = visual.TextStim(win=win, name='fixation2',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    
    # --- Initialize components for Routine "done" ---
    text_6 = visual.TextStim(win=win, name='text_6',
        text='Done!\nThank you for your time!',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.09, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # create some handy timers
    
    # global clock to track the time since experiment started
    if globalClock is None:
        # create a clock if not given one
        globalClock = core.Clock()
    if isinstance(globalClock, str):
        # if given a string, make a clock accoridng to it
        if globalClock == 'float':
            # get timestamps as a simple value
            globalClock = core.Clock(format='float')
        elif globalClock == 'iso':
            # get timestamps in ISO format
            globalClock = core.Clock(format='%Y-%m-%d_%H:%M:%S.%f%z')
        else:
            # get timestamps in a custom format
            globalClock = core.Clock(format=globalClock)
    if ioServer is not None:
        ioServer.syncClock(globalClock)
    logging.setDefaultClock(globalClock)
    if eyetracker is not None:
        eyetracker.enableEventReporting()
    # routine timer to track time remaining of each (possibly non-slip) routine
    routineTimer = core.Clock()
    win.flip()  # flip window to reset last flip timer
    # store the exact time the global clock started
    expInfo['expStart'] = data.getDateStr(
        format='%Y-%m-%d %Hh%M.%S.%f %z', fractionalSecondDigits=6
    )
    
    # --- Prepare to start Routine "trial" ---
    # create an object to store info about Routine trial
    trial = data.Routine(
        name='trial',
        components=[intro_text, space_to_begin_practice],
    )
    trial.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for space_to_begin_practice
    space_to_begin_practice.keys = []
    space_to_begin_practice.rt = []
    _space_to_begin_practice_allKeys = []
    # store start times for trial
    trial.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    trial.tStart = globalClock.getTime(format='float')
    trial.status = STARTED
    thisExp.addData('trial.started', trial.tStart)
    trial.maxDuration = 60
    # keep track of which components have finished
    trialComponents = trial.components
    for thisComponent in trial.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "trial" ---
    thisExp.currentRoutine = trial
    trial.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        # is it time to end the Routine? (based on local clock)
        if tThisFlip > trial.maxDuration-frameTolerance:
            trial.maxDurationReached = True
            continueRoutine = False
        
        # *intro_text* updates
        
        # if intro_text is starting this frame...
        if intro_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            intro_text.frameNStart = frameN  # exact frame index
            intro_text.tStart = t  # local t and not account for scr refresh
            intro_text.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(intro_text, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'intro_text.started')
            # update status
            intro_text.status = STARTED
            intro_text.setAutoDraw(True)
        
        # if intro_text is active this frame...
        if intro_text.status == STARTED:
            # update params
            pass
        
        # *space_to_begin_practice* updates
        waitOnFlip = False
        
        # if space_to_begin_practice is starting this frame...
        if space_to_begin_practice.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            space_to_begin_practice.frameNStart = frameN  # exact frame index
            space_to_begin_practice.tStart = t  # local t and not account for scr refresh
            space_to_begin_practice.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(space_to_begin_practice, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'space_to_begin_practice.started')
            # update status
            space_to_begin_practice.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(space_to_begin_practice.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(space_to_begin_practice.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if space_to_begin_practice.status == STARTED and not waitOnFlip:
            theseKeys = space_to_begin_practice.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _space_to_begin_practice_allKeys.extend(theseKeys)
            if len(_space_to_begin_practice_allKeys):
                space_to_begin_practice.keys = _space_to_begin_practice_allKeys[-1].name  # just the last key pressed
                space_to_begin_practice.rt = _space_to_begin_practice_allKeys[-1].rt
                space_to_begin_practice.duration = _space_to_begin_practice_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=trial,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            trial.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if trial.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in trial.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "trial" ---
    for thisComponent in trial.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for trial
    trial.tStop = globalClock.getTime(format='float')
    trial.tStopRefresh = tThisFlipGlobal
    thisExp.addData('trial.stopped', trial.tStop)
    # check responses
    if space_to_begin_practice.keys in ['', [], None]:  # No response was made
        space_to_begin_practice.keys = None
    thisExp.addData('space_to_begin_practice.keys',space_to_begin_practice.keys)
    if space_to_begin_practice.keys != None:  # we had a response
        thisExp.addData('space_to_begin_practice.rt', space_to_begin_practice.rt)
        thisExp.addData('space_to_begin_practice.duration', space_to_begin_practice.duration)
    thisExp.nextEntry()
    # the Routine "trial" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "instructions" ---
    # create an object to store info about Routine instructions
    instructions = data.Routine(
        name='instructions',
        components=[instructions_image, end_instructions],
    )
    instructions.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for end_instructions
    end_instructions.keys = []
    end_instructions.rt = []
    _end_instructions_allKeys = []
    # store start times for instructions
    instructions.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    instructions.tStart = globalClock.getTime(format='float')
    instructions.status = STARTED
    thisExp.addData('instructions.started', instructions.tStart)
    instructions.maxDuration = None
    # keep track of which components have finished
    instructionsComponents = instructions.components
    for thisComponent in instructions.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "instructions" ---
    thisExp.currentRoutine = instructions
    instructions.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *instructions_image* updates
        
        # if instructions_image is starting this frame...
        if instructions_image.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            instructions_image.frameNStart = frameN  # exact frame index
            instructions_image.tStart = t  # local t and not account for scr refresh
            instructions_image.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(instructions_image, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'instructions_image.started')
            # update status
            instructions_image.status = STARTED
            instructions_image.setAutoDraw(True)
        
        # if instructions_image is active this frame...
        if instructions_image.status == STARTED:
            # update params
            pass
        
        # *end_instructions* updates
        waitOnFlip = False
        
        # if end_instructions is starting this frame...
        if end_instructions.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            end_instructions.frameNStart = frameN  # exact frame index
            end_instructions.tStart = t  # local t and not account for scr refresh
            end_instructions.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(end_instructions, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'end_instructions.started')
            # update status
            end_instructions.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(end_instructions.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(end_instructions.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if end_instructions.status == STARTED and not waitOnFlip:
            theseKeys = end_instructions.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _end_instructions_allKeys.extend(theseKeys)
            if len(_end_instructions_allKeys):
                end_instructions.keys = _end_instructions_allKeys[-1].name  # just the last key pressed
                end_instructions.rt = _end_instructions_allKeys[-1].rt
                end_instructions.duration = _end_instructions_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=instructions,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            instructions.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if instructions.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in instructions.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "instructions" ---
    for thisComponent in instructions.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for instructions
    instructions.tStop = globalClock.getTime(format='float')
    instructions.tStopRefresh = tThisFlipGlobal
    thisExp.addData('instructions.stopped', instructions.tStop)
    # check responses
    if end_instructions.keys in ['', [], None]:  # No response was made
        end_instructions.keys = None
    thisExp.addData('end_instructions.keys',end_instructions.keys)
    if end_instructions.keys != None:  # we had a response
        thisExp.addData('end_instructions.rt', end_instructions.rt)
        thisExp.addData('end_instructions.duration', end_instructions.duration)
    thisExp.nextEntry()
    # the Routine "instructions" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    trials_2 = data.TrialHandler2(
        name='trials_2',
        nReps=1, 
        method='sequential', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions('countdown.csv'), 
        seed=None, 
        isTrials=True, 
    )
    thisExp.addLoop(trials_2)  # add the loop to the experiment
    thisTrial_2 = trials_2.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisTrial_2.rgb)
    if thisTrial_2 != None:
        for paramName in thisTrial_2:
            globals()[paramName] = thisTrial_2[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisTrial_2 in trials_2:
        trials_2.status = STARTED
        if hasattr(thisTrial_2, 'status'):
            thisTrial_2.status = STARTED
        currentLoop = trials_2
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisTrial_2.rgb)
        if thisTrial_2 != None:
            for paramName in thisTrial_2:
                globals()[paramName] = thisTrial_2[paramName]
        
        # --- Prepare to start Routine "countdown" ---
        # create an object to store info about Routine countdown
        countdown = data.Routine(
            name='countdown',
            components=[countdown_text],
        )
        countdown.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        countdown_text.setText(count_nums)
        # store start times for countdown
        countdown.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        countdown.tStart = globalClock.getTime(format='float')
        countdown.status = STARTED
        thisExp.addData('countdown.started', countdown.tStart)
        countdown.maxDuration = None
        # keep track of which components have finished
        countdownComponents = countdown.components
        for thisComponent in countdown.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "countdown" ---
        thisExp.currentRoutine = countdown
        countdown.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 1.0:
            # if trial has changed, end Routine now
            if hasattr(thisTrial_2, 'status') and thisTrial_2.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *countdown_text* updates
            
            # if countdown_text is starting this frame...
            if countdown_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                countdown_text.frameNStart = frameN  # exact frame index
                countdown_text.tStart = t  # local t and not account for scr refresh
                countdown_text.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(countdown_text, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'countdown_text.started')
                # update status
                countdown_text.status = STARTED
                countdown_text.setAutoDraw(True)
            
            # if countdown_text is active this frame...
            if countdown_text.status == STARTED:
                # update params
                pass
            
            # if countdown_text is stopping this frame...
            if countdown_text.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > countdown_text.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    countdown_text.tStop = t  # not accounting for scr refresh
                    countdown_text.tStopRefresh = tThisFlipGlobal  # on global time
                    countdown_text.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'countdown_text.stopped')
                    # update status
                    countdown_text.status = FINISHED
                    countdown_text.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=countdown,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                countdown.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if countdown.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in countdown.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "countdown" ---
        for thisComponent in countdown.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for countdown
        countdown.tStop = globalClock.getTime(format='float')
        countdown.tStopRefresh = tThisFlipGlobal
        thisExp.addData('countdown.stopped', countdown.tStop)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if countdown.maxDurationReached:
            routineTimer.addTime(-countdown.maxDuration)
        elif countdown.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-1.000000)
        # mark thisTrial_2 as finished
        if hasattr(thisTrial_2, 'status'):
            thisTrial_2.status = FINISHED
        # if awaiting a pause, pause now
        if trials_2.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            trials_2.status = STARTED
        thisExp.nextEntry()
        
    # completed 1 repeats of 'trials_2'
    trials_2.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "little_break" ---
    # create an object to store info about Routine little_break
    little_break = data.Routine(
        name='little_break',
        components=[text_4],
    )
    little_break.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # store start times for little_break
    little_break.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    little_break.tStart = globalClock.getTime(format='float')
    little_break.status = STARTED
    thisExp.addData('little_break.started', little_break.tStart)
    little_break.maxDuration = 1.5
    # keep track of which components have finished
    little_breakComponents = little_break.components
    for thisComponent in little_break.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "little_break" ---
    thisExp.currentRoutine = little_break
    little_break.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 1.5:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        # is it time to end the Routine? (based on local clock)
        if tThisFlip > little_break.maxDuration-frameTolerance:
            little_break.maxDurationReached = True
            continueRoutine = False
        
        # *text_4* updates
        
        # if text_4 is starting this frame...
        if text_4.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_4.frameNStart = frameN  # exact frame index
            text_4.tStart = t  # local t and not account for scr refresh
            text_4.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_4, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_4.started')
            # update status
            text_4.status = STARTED
            text_4.setAutoDraw(True)
        
        # if text_4 is active this frame...
        if text_4.status == STARTED:
            # update params
            pass
        
        # if text_4 is stopping this frame...
        if text_4.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_4.tStartRefresh + 1.5-frameTolerance:
                # keep track of stop time/frame for later
                text_4.tStop = t  # not accounting for scr refresh
                text_4.tStopRefresh = tThisFlipGlobal  # on global time
                text_4.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_4.stopped')
                # update status
                text_4.status = FINISHED
                text_4.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=little_break,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            little_break.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if little_break.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in little_break.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "little_break" ---
    for thisComponent in little_break.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for little_break
    little_break.tStop = globalClock.getTime(format='float')
    little_break.tStopRefresh = tThisFlipGlobal
    thisExp.addData('little_break.stopped', little_break.tStop)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if little_break.maxDurationReached:
        routineTimer.addTime(-little_break.maxDuration)
    elif little_break.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-1.500000)
    thisExp.nextEntry()
    
    # set up handler to look after randomisation of conditions etc
    practice_loop = data.TrialHandler2(
        name='practice_loop',
        nReps=1, 
        method='sequential', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions('practice_conditions.csv'), 
        seed=None, 
        isTrials=True, 
    )
    thisExp.addLoop(practice_loop)  # add the loop to the experiment
    thisPractice_loop = practice_loop.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisPractice_loop.rgb)
    if thisPractice_loop != None:
        for paramName in thisPractice_loop:
            globals()[paramName] = thisPractice_loop[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisPractice_loop in practice_loop:
        practice_loop.status = STARTED
        if hasattr(thisPractice_loop, 'status'):
            thisPractice_loop.status = STARTED
        currentLoop = practice_loop
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisPractice_loop.rgb)
        if thisPractice_loop != None:
            for paramName in thisPractice_loop:
                globals()[paramName] = thisPractice_loop[paramName]
        
        # --- Prepare to start Routine "practice_run" ---
        # create an object to store info about Routine practice_run
        practice_run = data.Routine(
            name='practice_run',
            components=[practice_xo, press_practice, fixation_p],
        )
        practice_run.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        practice_xo.setText(stimulus)
        # create starting attributes for press_practice
        press_practice.keys = []
        press_practice.rt = []
        _press_practice_allKeys = []
        fixation_p.setText('+')
        # store start times for practice_run
        practice_run.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        practice_run.tStart = globalClock.getTime(format='float')
        practice_run.status = STARTED
        thisExp.addData('practice_run.started', practice_run.tStart)
        practice_run.maxDuration = None
        # keep track of which components have finished
        practice_runComponents = practice_run.components
        for thisComponent in practice_run.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "practice_run" ---
        thisExp.currentRoutine = practice_run
        practice_run.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 2.0:
            # if trial has changed, end Routine now
            if hasattr(thisPractice_loop, 'status') and thisPractice_loop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *practice_xo* updates
            
            # if practice_xo is starting this frame...
            if practice_xo.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                practice_xo.frameNStart = frameN  # exact frame index
                practice_xo.tStart = t  # local t and not account for scr refresh
                practice_xo.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(practice_xo, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'practice_xo.started')
                # update status
                practice_xo.status = STARTED
                practice_xo.setAutoDraw(True)
            
            # if practice_xo is active this frame...
            if practice_xo.status == STARTED:
                # update params
                pass
            
            # if practice_xo is stopping this frame...
            if practice_xo.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > practice_xo.tStartRefresh + 0.38-frameTolerance:
                    # keep track of stop time/frame for later
                    practice_xo.tStop = t  # not accounting for scr refresh
                    practice_xo.tStopRefresh = tThisFlipGlobal  # on global time
                    practice_xo.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'practice_xo.stopped')
                    # update status
                    practice_xo.status = FINISHED
                    practice_xo.setAutoDraw(False)
            
            # *press_practice* updates
            waitOnFlip = False
            
            # if press_practice is starting this frame...
            if press_practice.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                press_practice.frameNStart = frameN  # exact frame index
                press_practice.tStart = t  # local t and not account for scr refresh
                press_practice.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(press_practice, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'press_practice.started')
                # update status
                press_practice.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(press_practice.clock.reset)  # t=0 on next screen flip
                win.callOnFlip(press_practice.clearEvents, eventType='keyboard')  # clear events on next screen flip
            
            # if press_practice is stopping this frame...
            if press_practice.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > press_practice.tStartRefresh + 2-frameTolerance:
                    # keep track of stop time/frame for later
                    press_practice.tStop = t  # not accounting for scr refresh
                    press_practice.tStopRefresh = tThisFlipGlobal  # on global time
                    press_practice.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'press_practice.stopped')
                    # update status
                    press_practice.status = FINISHED
                    press_practice.status = FINISHED
            if press_practice.status == STARTED and not waitOnFlip:
                theseKeys = press_practice.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
                _press_practice_allKeys.extend(theseKeys)
                if len(_press_practice_allKeys):
                    press_practice.keys = _press_practice_allKeys[0].name  # just the first key pressed
                    press_practice.rt = _press_practice_allKeys[0].rt
                    press_practice.duration = _press_practice_allKeys[0].duration
                    # was this correct?
                    if (press_practice.keys == str(corrAns)) or (press_practice.keys == corrAns):
                        press_practice.corr = 1
                    else:
                        press_practice.corr = 0
                    # a response ends the routine
                    continueRoutine = False
            
            # *fixation_p* updates
            
            # if fixation_p is starting this frame...
            if fixation_p.status == NOT_STARTED and t >= 0.38-frameTolerance:
                # keep track of start time/frame for later
                fixation_p.frameNStart = frameN  # exact frame index
                fixation_p.tStart = t  # local t and not account for scr refresh
                fixation_p.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(fixation_p, 'tStartRefresh')  # time at next scr refresh
                # update status
                fixation_p.status = STARTED
                fixation_p.setAutoDraw(True)
            
            # if fixation_p is active this frame...
            if fixation_p.status == STARTED:
                # update params
                pass
            
            # if fixation_p is stopping this frame...
            if fixation_p.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > fixation_p.tStartRefresh + 1.62-frameTolerance:
                    # keep track of stop time/frame for later
                    fixation_p.tStop = t  # not accounting for scr refresh
                    fixation_p.tStopRefresh = tThisFlipGlobal  # on global time
                    fixation_p.frameNStop = frameN  # exact frame index
                    # update status
                    fixation_p.status = FINISHED
                    fixation_p.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=practice_run,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                practice_run.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if practice_run.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in practice_run.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "practice_run" ---
        for thisComponent in practice_run.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for practice_run
        practice_run.tStop = globalClock.getTime(format='float')
        practice_run.tStopRefresh = tThisFlipGlobal
        thisExp.addData('practice_run.stopped', practice_run.tStop)
        # check responses
        if press_practice.keys in ['', [], None]:  # No response was made
            press_practice.keys = None
            # was no response the correct answer?!
            if str(corrAns).lower() == 'none':
               press_practice.corr = 1;  # correct non-response
            else:
               press_practice.corr = 0;  # failed to respond (incorrectly)
        # store data for practice_loop (TrialHandler)
        practice_loop.addData('press_practice.keys',press_practice.keys)
        practice_loop.addData('press_practice.corr', press_practice.corr)
        if press_practice.keys != None:  # we had a response
            practice_loop.addData('press_practice.rt', press_practice.rt)
            practice_loop.addData('press_practice.duration', press_practice.duration)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if practice_run.maxDurationReached:
            routineTimer.addTime(-practice_run.maxDuration)
        elif practice_run.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-2.000000)
        
        # --- Prepare to start Routine "feedback" ---
        # create an object to store info about Routine feedback
        feedback = data.Routine(
            name='feedback',
            components=[feedback_text, fix],
        )
        feedback.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from code_8
        if press_practice.corr:
            fb_text = "Correct"
            fb_color = "green"
        else:
            if stimulus == "X":
                fb_text = "Wrong - don't press when X appears"
            else:
                fb_text = "Missed - press [Space] when O appears"
            fb_color = "darkred"
        feedback_text.setColor(fb_color, colorSpace='rgb')
        feedback_text.setText(fb_text)
        # store start times for feedback
        feedback.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        feedback.tStart = globalClock.getTime(format='float')
        feedback.status = STARTED
        thisExp.addData('feedback.started', feedback.tStart)
        feedback.maxDuration = None
        # keep track of which components have finished
        feedbackComponents = feedback.components
        for thisComponent in feedback.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "feedback" ---
        thisExp.currentRoutine = feedback
        feedback.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 1.8:
            # if trial has changed, end Routine now
            if hasattr(thisPractice_loop, 'status') and thisPractice_loop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *feedback_text* updates
            
            # if feedback_text is starting this frame...
            if feedback_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                feedback_text.frameNStart = frameN  # exact frame index
                feedback_text.tStart = t  # local t and not account for scr refresh
                feedback_text.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(feedback_text, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'feedback_text.started')
                # update status
                feedback_text.status = STARTED
                feedback_text.setAutoDraw(True)
            
            # if feedback_text is active this frame...
            if feedback_text.status == STARTED:
                # update params
                pass
            
            # if feedback_text is stopping this frame...
            if feedback_text.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > feedback_text.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    feedback_text.tStop = t  # not accounting for scr refresh
                    feedback_text.tStopRefresh = tThisFlipGlobal  # on global time
                    feedback_text.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'feedback_text.stopped')
                    # update status
                    feedback_text.status = FINISHED
                    feedback_text.setAutoDraw(False)
            
            # *fix* updates
            
            # if fix is starting this frame...
            if fix.status == NOT_STARTED and tThisFlip >= 1-frameTolerance:
                # keep track of start time/frame for later
                fix.frameNStart = frameN  # exact frame index
                fix.tStart = t  # local t and not account for scr refresh
                fix.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(fix, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'fix.started')
                # update status
                fix.status = STARTED
                fix.setAutoDraw(True)
            
            # if fix is active this frame...
            if fix.status == STARTED:
                # update params
                pass
            
            # if fix is stopping this frame...
            if fix.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > fix.tStartRefresh + 0.8-frameTolerance:
                    # keep track of stop time/frame for later
                    fix.tStop = t  # not accounting for scr refresh
                    fix.tStopRefresh = tThisFlipGlobal  # on global time
                    fix.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'fix.stopped')
                    # update status
                    fix.status = FINISHED
                    fix.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=feedback,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                feedback.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if feedback.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in feedback.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "feedback" ---
        for thisComponent in feedback.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for feedback
        feedback.tStop = globalClock.getTime(format='float')
        feedback.tStopRefresh = tThisFlipGlobal
        thisExp.addData('feedback.stopped', feedback.tStop)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if feedback.maxDurationReached:
            routineTimer.addTime(-feedback.maxDuration)
        elif feedback.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-1.800000)
        # mark thisPractice_loop as finished
        if hasattr(thisPractice_loop, 'status'):
            thisPractice_loop.status = FINISHED
        # if awaiting a pause, pause now
        if practice_loop.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            practice_loop.status = STARTED
        thisExp.nextEntry()
        
    # completed 1 repeats of 'practice_loop'
    practice_loop.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "little_break_before_start" ---
    # create an object to store info about Routine little_break_before_start
    little_break_before_start = data.Routine(
        name='little_break_before_start',
        components=[before_1_text],
    )
    little_break_before_start.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # store start times for little_break_before_start
    little_break_before_start.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    little_break_before_start.tStart = globalClock.getTime(format='float')
    little_break_before_start.status = STARTED
    thisExp.addData('little_break_before_start.started', little_break_before_start.tStart)
    little_break_before_start.maxDuration = None
    # keep track of which components have finished
    little_break_before_startComponents = little_break_before_start.components
    for thisComponent in little_break_before_start.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "little_break_before_start" ---
    thisExp.currentRoutine = little_break_before_start
    little_break_before_start.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 10.0:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *before_1_text* updates
        
        # if before_1_text is starting this frame...
        if before_1_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            before_1_text.frameNStart = frameN  # exact frame index
            before_1_text.tStart = t  # local t and not account for scr refresh
            before_1_text.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(before_1_text, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'before_1_text.started')
            # update status
            before_1_text.status = STARTED
            before_1_text.setAutoDraw(True)
        
        # if before_1_text is active this frame...
        if before_1_text.status == STARTED:
            # update params
            pass
        
        # if before_1_text is stopping this frame...
        if before_1_text.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > before_1_text.tStartRefresh + 10-frameTolerance:
                # keep track of stop time/frame for later
                before_1_text.tStop = t  # not accounting for scr refresh
                before_1_text.tStopRefresh = tThisFlipGlobal  # on global time
                before_1_text.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'before_1_text.stopped')
                # update status
                before_1_text.status = FINISHED
                before_1_text.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=little_break_before_start,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            little_break_before_start.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if little_break_before_start.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in little_break_before_start.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "little_break_before_start" ---
    for thisComponent in little_break_before_start.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for little_break_before_start
    little_break_before_start.tStop = globalClock.getTime(format='float')
    little_break_before_start.tStopRefresh = tThisFlipGlobal
    thisExp.addData('little_break_before_start.stopped', little_break_before_start.tStop)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if little_break_before_start.maxDurationReached:
        routineTimer.addTime(-little_break_before_start.maxDuration)
    elif little_break_before_start.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-10.000000)
    thisExp.nextEntry()
    
    # --- Prepare to start Routine "press_to_begin_1" ---
    # create an object to store info about Routine press_to_begin_1
    press_to_begin_1 = data.Routine(
        name='press_to_begin_1',
        components=[text, space_to_begin_1],
    )
    press_to_begin_1.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for space_to_begin_1
    space_to_begin_1.keys = []
    space_to_begin_1.rt = []
    _space_to_begin_1_allKeys = []
    # store start times for press_to_begin_1
    press_to_begin_1.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    press_to_begin_1.tStart = globalClock.getTime(format='float')
    press_to_begin_1.status = STARTED
    thisExp.addData('press_to_begin_1.started', press_to_begin_1.tStart)
    press_to_begin_1.maxDuration = None
    # keep track of which components have finished
    press_to_begin_1Components = press_to_begin_1.components
    for thisComponent in press_to_begin_1.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "press_to_begin_1" ---
    thisExp.currentRoutine = press_to_begin_1
    press_to_begin_1.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text* updates
        
        # if text is starting this frame...
        if text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text.frameNStart = frameN  # exact frame index
            text.tStart = t  # local t and not account for scr refresh
            text.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text.started')
            # update status
            text.status = STARTED
            text.setAutoDraw(True)
        
        # if text is active this frame...
        if text.status == STARTED:
            # update params
            pass
        
        # *space_to_begin_1* updates
        waitOnFlip = False
        
        # if space_to_begin_1 is starting this frame...
        if space_to_begin_1.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            space_to_begin_1.frameNStart = frameN  # exact frame index
            space_to_begin_1.tStart = t  # local t and not account for scr refresh
            space_to_begin_1.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(space_to_begin_1, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'space_to_begin_1.started')
            # update status
            space_to_begin_1.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(space_to_begin_1.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(space_to_begin_1.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if space_to_begin_1.status == STARTED and not waitOnFlip:
            theseKeys = space_to_begin_1.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _space_to_begin_1_allKeys.extend(theseKeys)
            if len(_space_to_begin_1_allKeys):
                space_to_begin_1.keys = _space_to_begin_1_allKeys[0].name  # just the first key pressed
                space_to_begin_1.rt = _space_to_begin_1_allKeys[0].rt
                space_to_begin_1.duration = _space_to_begin_1_allKeys[0].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=press_to_begin_1,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            press_to_begin_1.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if press_to_begin_1.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in press_to_begin_1.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "press_to_begin_1" ---
    for thisComponent in press_to_begin_1.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for press_to_begin_1
    press_to_begin_1.tStop = globalClock.getTime(format='float')
    press_to_begin_1.tStopRefresh = tThisFlipGlobal
    thisExp.addData('press_to_begin_1.stopped', press_to_begin_1.tStop)
    # check responses
    if space_to_begin_1.keys in ['', [], None]:  # No response was made
        space_to_begin_1.keys = None
    thisExp.addData('space_to_begin_1.keys',space_to_begin_1.keys)
    if space_to_begin_1.keys != None:  # we had a response
        thisExp.addData('space_to_begin_1.rt', space_to_begin_1.rt)
        thisExp.addData('space_to_begin_1.duration', space_to_begin_1.duration)
    thisExp.nextEntry()
    # the Routine "press_to_begin_1" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    trials = data.TrialHandler2(
        name='trials',
        nReps=1, 
        method='sequential', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions('countdown.csv'), 
        seed=None, 
        isTrials=True, 
    )
    thisExp.addLoop(trials)  # add the loop to the experiment
    thisTrial = trials.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisTrial.rgb)
    if thisTrial != None:
        for paramName in thisTrial:
            globals()[paramName] = thisTrial[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisTrial in trials:
        trials.status = STARTED
        if hasattr(thisTrial, 'status'):
            thisTrial.status = STARTED
        currentLoop = trials
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisTrial.rgb)
        if thisTrial != None:
            for paramName in thisTrial:
                globals()[paramName] = thisTrial[paramName]
        
        # --- Prepare to start Routine "countdown" ---
        # create an object to store info about Routine countdown
        countdown = data.Routine(
            name='countdown',
            components=[countdown_text],
        )
        countdown.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        countdown_text.setText(count_nums)
        # store start times for countdown
        countdown.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        countdown.tStart = globalClock.getTime(format='float')
        countdown.status = STARTED
        thisExp.addData('countdown.started', countdown.tStart)
        countdown.maxDuration = None
        # keep track of which components have finished
        countdownComponents = countdown.components
        for thisComponent in countdown.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "countdown" ---
        thisExp.currentRoutine = countdown
        countdown.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 1.0:
            # if trial has changed, end Routine now
            if hasattr(thisTrial, 'status') and thisTrial.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *countdown_text* updates
            
            # if countdown_text is starting this frame...
            if countdown_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                countdown_text.frameNStart = frameN  # exact frame index
                countdown_text.tStart = t  # local t and not account for scr refresh
                countdown_text.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(countdown_text, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'countdown_text.started')
                # update status
                countdown_text.status = STARTED
                countdown_text.setAutoDraw(True)
            
            # if countdown_text is active this frame...
            if countdown_text.status == STARTED:
                # update params
                pass
            
            # if countdown_text is stopping this frame...
            if countdown_text.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > countdown_text.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    countdown_text.tStop = t  # not accounting for scr refresh
                    countdown_text.tStopRefresh = tThisFlipGlobal  # on global time
                    countdown_text.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'countdown_text.stopped')
                    # update status
                    countdown_text.status = FINISHED
                    countdown_text.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=countdown,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                countdown.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if countdown.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in countdown.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "countdown" ---
        for thisComponent in countdown.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for countdown
        countdown.tStop = globalClock.getTime(format='float')
        countdown.tStopRefresh = tThisFlipGlobal
        thisExp.addData('countdown.stopped', countdown.tStop)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if countdown.maxDurationReached:
            routineTimer.addTime(-countdown.maxDuration)
        elif countdown.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-1.000000)
        # mark thisTrial as finished
        if hasattr(thisTrial, 'status'):
            thisTrial.status = FINISHED
        # if awaiting a pause, pause now
        if trials.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            trials.status = STARTED
        thisExp.nextEntry()
        
    # completed 1 repeats of 'trials'
    trials.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "first_int1" ---
    # create an object to store info about Routine first_int1
    first_int1 = data.Routine(
        name='first_int1',
        components=[text_5],
    )
    first_int1.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from code_2
    noise1.play()
    # store start times for first_int1
    first_int1.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    first_int1.tStart = globalClock.getTime(format='float')
    first_int1.status = STARTED
    thisExp.addData('first_int1.started', first_int1.tStart)
    first_int1.maxDuration = None
    # keep track of which components have finished
    first_int1Components = first_int1.components
    for thisComponent in first_int1.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "first_int1" ---
    thisExp.currentRoutine = first_int1
    first_int1.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 2.0:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_5* updates
        
        # if text_5 is starting this frame...
        if text_5.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_5.frameNStart = frameN  # exact frame index
            text_5.tStart = t  # local t and not account for scr refresh
            text_5.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_5, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_5.started')
            # update status
            text_5.status = STARTED
            text_5.setAutoDraw(True)
        
        # if text_5 is active this frame...
        if text_5.status == STARTED:
            # update params
            pass
        
        # if text_5 is stopping this frame...
        if text_5.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_5.tStartRefresh + 2-frameTolerance:
                # keep track of stop time/frame for later
                text_5.tStop = t  # not accounting for scr refresh
                text_5.tStopRefresh = tThisFlipGlobal  # on global time
                text_5.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_5.stopped')
                # update status
                text_5.status = FINISHED
                text_5.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=first_int1,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            first_int1.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if first_int1.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in first_int1.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "first_int1" ---
    for thisComponent in first_int1.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for first_int1
    first_int1.tStop = globalClock.getTime(format='float')
    first_int1.tStopRefresh = tThisFlipGlobal
    thisExp.addData('first_int1.stopped', first_int1.tStop)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if first_int1.maxDurationReached:
        routineTimer.addTime(-first_int1.maxDuration)
    elif first_int1.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-2.000000)
    thisExp.nextEntry()
    
    # set up handler to look after randomisation of conditions etc
    block1_loop = data.TrialHandler2(
        name='block1_loop',
        nReps=1, 
        method='sequential', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions('block1_trials.csv'), 
        seed=None, 
        isTrials=True, 
    )
    thisExp.addLoop(block1_loop)  # add the loop to the experiment
    thisBlock1_loop = block1_loop.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisBlock1_loop.rgb)
    if thisBlock1_loop != None:
        for paramName in thisBlock1_loop:
            globals()[paramName] = thisBlock1_loop[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisBlock1_loop in block1_loop:
        block1_loop.status = STARTED
        if hasattr(thisBlock1_loop, 'status'):
            thisBlock1_loop.status = STARTED
        currentLoop = block1_loop
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisBlock1_loop.rgb)
        if thisBlock1_loop != None:
            for paramName in thisBlock1_loop:
                globals()[paramName] = thisBlock1_loop[paramName]
        
        # --- Prepare to start Routine "block1" ---
        # create an object to store info about Routine block1
        block1 = data.Routine(
            name='block1',
            components=[block1_XO, press_block_1, fixation1],
        )
        block1.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        block1_XO.setText(stimulus)
        # create starting attributes for press_block_1
        press_block_1.keys = []
        press_block_1.rt = []
        _press_block_1_allKeys = []
        fixation1.setText('+')
        # Run 'Begin Routine' code from code_6
        thisExp.addData('noise_dB', block1_dB)
        thisExp.addData('block_num', 1)
        # store start times for block1
        block1.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        block1.tStart = globalClock.getTime(format='float')
        block1.status = STARTED
        thisExp.addData('block1.started', block1.tStart)
        block1.maxDuration = None
        # keep track of which components have finished
        block1Components = block1.components
        for thisComponent in block1.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "block1" ---
        thisExp.currentRoutine = block1
        block1.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisBlock1_loop, 'status') and thisBlock1_loop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *block1_XO* updates
            
            # if block1_XO is starting this frame...
            if block1_XO.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                block1_XO.frameNStart = frameN  # exact frame index
                block1_XO.tStart = t  # local t and not account for scr refresh
                block1_XO.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(block1_XO, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'block1_XO.started')
                # update status
                block1_XO.status = STARTED
                block1_XO.setAutoDraw(True)
            
            # if block1_XO is active this frame...
            if block1_XO.status == STARTED:
                # update params
                pass
            
            # if block1_XO is stopping this frame...
            if block1_XO.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > block1_XO.tStartRefresh + stim_dur-frameTolerance:
                    # keep track of stop time/frame for later
                    block1_XO.tStop = t  # not accounting for scr refresh
                    block1_XO.tStopRefresh = tThisFlipGlobal  # on global time
                    block1_XO.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'block1_XO.stopped')
                    # update status
                    block1_XO.status = FINISHED
                    block1_XO.setAutoDraw(False)
            
            # *press_block_1* updates
            waitOnFlip = False
            
            # if press_block_1 is starting this frame...
            if press_block_1.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                press_block_1.frameNStart = frameN  # exact frame index
                press_block_1.tStart = t  # local t and not account for scr refresh
                press_block_1.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(press_block_1, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'press_block_1.started')
                # update status
                press_block_1.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(press_block_1.clock.reset)  # t=0 on next screen flip
                win.callOnFlip(press_block_1.clearEvents, eventType='keyboard')  # clear events on next screen flip
            
            # if press_block_1 is stopping this frame...
            if press_block_1.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > press_block_1.tStartRefresh + trial_dur-frameTolerance:
                    # keep track of stop time/frame for later
                    press_block_1.tStop = t  # not accounting for scr refresh
                    press_block_1.tStopRefresh = tThisFlipGlobal  # on global time
                    press_block_1.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'press_block_1.stopped')
                    # update status
                    press_block_1.status = FINISHED
                    press_block_1.status = FINISHED
            if press_block_1.status == STARTED and not waitOnFlip:
                theseKeys = press_block_1.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
                _press_block_1_allKeys.extend(theseKeys)
                if len(_press_block_1_allKeys):
                    press_block_1.keys = _press_block_1_allKeys[0].name  # just the first key pressed
                    press_block_1.rt = _press_block_1_allKeys[0].rt
                    press_block_1.duration = _press_block_1_allKeys[0].duration
                    # was this correct?
                    if (press_block_1.keys == str(corrAns)) or (press_block_1.keys == corrAns):
                        press_block_1.corr = 1
                    else:
                        press_block_1.corr = 0
            
            # *fixation1* updates
            
            # if fixation1 is starting this frame...
            if fixation1.status == NOT_STARTED and t >= stim_dur-frameTolerance:
                # keep track of start time/frame for later
                fixation1.frameNStart = frameN  # exact frame index
                fixation1.tStart = t  # local t and not account for scr refresh
                fixation1.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(fixation1, 'tStartRefresh')  # time at next scr refresh
                # update status
                fixation1.status = STARTED
                fixation1.setAutoDraw(True)
            
            # if fixation1 is active this frame...
            if fixation1.status == STARTED:
                # update params
                pass
            
            # if fixation1 is stopping this frame...
            if fixation1.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > fixation1.tStartRefresh + blank_dur-frameTolerance:
                    # keep track of stop time/frame for later
                    fixation1.tStop = t  # not accounting for scr refresh
                    fixation1.tStopRefresh = tThisFlipGlobal  # on global time
                    fixation1.frameNStop = frameN  # exact frame index
                    # update status
                    fixation1.status = FINISHED
                    fixation1.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=block1,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                block1.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if block1.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in block1.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "block1" ---
        for thisComponent in block1.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for block1
        block1.tStop = globalClock.getTime(format='float')
        block1.tStopRefresh = tThisFlipGlobal
        thisExp.addData('block1.stopped', block1.tStop)
        # check responses
        if press_block_1.keys in ['', [], None]:  # No response was made
            press_block_1.keys = None
            # was no response the correct answer?!
            if str(corrAns).lower() == 'none':
               press_block_1.corr = 1;  # correct non-response
            else:
               press_block_1.corr = 0;  # failed to respond (incorrectly)
        # store data for block1_loop (TrialHandler)
        block1_loop.addData('press_block_1.keys',press_block_1.keys)
        block1_loop.addData('press_block_1.corr', press_block_1.corr)
        if press_block_1.keys != None:  # we had a response
            block1_loop.addData('press_block_1.rt', press_block_1.rt)
            block1_loop.addData('press_block_1.duration', press_block_1.duration)
        # the Routine "block1" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        # mark thisBlock1_loop as finished
        if hasattr(thisBlock1_loop, 'status'):
            thisBlock1_loop.status = FINISHED
        # if awaiting a pause, pause now
        if block1_loop.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            block1_loop.status = STARTED
        thisExp.nextEntry()
        
    # completed 1 repeats of 'block1_loop'
    block1_loop.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "break_between_db_change" ---
    # create an object to store info about Routine break_between_db_change
    break_between_db_change = data.Routine(
        name='break_between_db_change',
        components=[break_between],
    )
    break_between_db_change.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from code_3
    noise1.stop()
    # store start times for break_between_db_change
    break_between_db_change.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    break_between_db_change.tStart = globalClock.getTime(format='float')
    break_between_db_change.status = STARTED
    thisExp.addData('break_between_db_change.started', break_between_db_change.tStart)
    break_between_db_change.maxDuration = None
    # keep track of which components have finished
    break_between_db_changeComponents = break_between_db_change.components
    for thisComponent in break_between_db_change.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "break_between_db_change" ---
    thisExp.currentRoutine = break_between_db_change
    break_between_db_change.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 30.0:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *break_between* updates
        
        # if break_between is starting this frame...
        if break_between.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            break_between.frameNStart = frameN  # exact frame index
            break_between.tStart = t  # local t and not account for scr refresh
            break_between.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(break_between, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'break_between.started')
            # update status
            break_between.status = STARTED
            break_between.setAutoDraw(True)
        
        # if break_between is active this frame...
        if break_between.status == STARTED:
            # update params
            pass
        
        # if break_between is stopping this frame...
        if break_between.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > break_between.tStartRefresh + 30-frameTolerance:
                # keep track of stop time/frame for later
                break_between.tStop = t  # not accounting for scr refresh
                break_between.tStopRefresh = tThisFlipGlobal  # on global time
                break_between.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'break_between.stopped')
                # update status
                break_between.status = FINISHED
                break_between.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=break_between_db_change,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            break_between_db_change.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if break_between_db_change.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in break_between_db_change.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "break_between_db_change" ---
    for thisComponent in break_between_db_change.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for break_between_db_change
    break_between_db_change.tStop = globalClock.getTime(format='float')
    break_between_db_change.tStopRefresh = tThisFlipGlobal
    thisExp.addData('break_between_db_change.stopped', break_between_db_change.tStop)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if break_between_db_change.maxDurationReached:
        routineTimer.addTime(-break_between_db_change.maxDuration)
    elif break_between_db_change.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-30.000000)
    thisExp.nextEntry()
    
    # --- Prepare to start Routine "press__to_cont" ---
    # create an object to store info about Routine press__to_cont
    press__to_cont = data.Routine(
        name='press__to_cont',
        components=[text_2, space_to_begin_2],
    )
    press__to_cont.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for space_to_begin_2
    space_to_begin_2.keys = []
    space_to_begin_2.rt = []
    _space_to_begin_2_allKeys = []
    # store start times for press__to_cont
    press__to_cont.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    press__to_cont.tStart = globalClock.getTime(format='float')
    press__to_cont.status = STARTED
    thisExp.addData('press__to_cont.started', press__to_cont.tStart)
    press__to_cont.maxDuration = None
    # keep track of which components have finished
    press__to_contComponents = press__to_cont.components
    for thisComponent in press__to_cont.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "press__to_cont" ---
    thisExp.currentRoutine = press__to_cont
    press__to_cont.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_2* updates
        
        # if text_2 is starting this frame...
        if text_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_2.frameNStart = frameN  # exact frame index
            text_2.tStart = t  # local t and not account for scr refresh
            text_2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_2, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_2.started')
            # update status
            text_2.status = STARTED
            text_2.setAutoDraw(True)
        
        # if text_2 is active this frame...
        if text_2.status == STARTED:
            # update params
            pass
        
        # *space_to_begin_2* updates
        waitOnFlip = False
        
        # if space_to_begin_2 is starting this frame...
        if space_to_begin_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            space_to_begin_2.frameNStart = frameN  # exact frame index
            space_to_begin_2.tStart = t  # local t and not account for scr refresh
            space_to_begin_2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(space_to_begin_2, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'space_to_begin_2.started')
            # update status
            space_to_begin_2.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(space_to_begin_2.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(space_to_begin_2.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if space_to_begin_2.status == STARTED and not waitOnFlip:
            theseKeys = space_to_begin_2.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _space_to_begin_2_allKeys.extend(theseKeys)
            if len(_space_to_begin_2_allKeys):
                space_to_begin_2.keys = _space_to_begin_2_allKeys[-1].name  # just the last key pressed
                space_to_begin_2.rt = _space_to_begin_2_allKeys[-1].rt
                space_to_begin_2.duration = _space_to_begin_2_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=press__to_cont,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            press__to_cont.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if press__to_cont.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in press__to_cont.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "press__to_cont" ---
    for thisComponent in press__to_cont.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for press__to_cont
    press__to_cont.tStop = globalClock.getTime(format='float')
    press__to_cont.tStopRefresh = tThisFlipGlobal
    thisExp.addData('press__to_cont.stopped', press__to_cont.tStop)
    # check responses
    if space_to_begin_2.keys in ['', [], None]:  # No response was made
        space_to_begin_2.keys = None
    thisExp.addData('space_to_begin_2.keys',space_to_begin_2.keys)
    if space_to_begin_2.keys != None:  # we had a response
        thisExp.addData('space_to_begin_2.rt', space_to_begin_2.rt)
        thisExp.addData('space_to_begin_2.duration', space_to_begin_2.duration)
    thisExp.nextEntry()
    # the Routine "press__to_cont" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    trials_3 = data.TrialHandler2(
        name='trials_3',
        nReps=1, 
        method='sequential', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions('countdown.csv'), 
        seed=None, 
        isTrials=True, 
    )
    thisExp.addLoop(trials_3)  # add the loop to the experiment
    thisTrial_3 = trials_3.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisTrial_3.rgb)
    if thisTrial_3 != None:
        for paramName in thisTrial_3:
            globals()[paramName] = thisTrial_3[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisTrial_3 in trials_3:
        trials_3.status = STARTED
        if hasattr(thisTrial_3, 'status'):
            thisTrial_3.status = STARTED
        currentLoop = trials_3
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisTrial_3.rgb)
        if thisTrial_3 != None:
            for paramName in thisTrial_3:
                globals()[paramName] = thisTrial_3[paramName]
        
        # --- Prepare to start Routine "countdown" ---
        # create an object to store info about Routine countdown
        countdown = data.Routine(
            name='countdown',
            components=[countdown_text],
        )
        countdown.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        countdown_text.setText(count_nums)
        # store start times for countdown
        countdown.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        countdown.tStart = globalClock.getTime(format='float')
        countdown.status = STARTED
        thisExp.addData('countdown.started', countdown.tStart)
        countdown.maxDuration = None
        # keep track of which components have finished
        countdownComponents = countdown.components
        for thisComponent in countdown.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "countdown" ---
        thisExp.currentRoutine = countdown
        countdown.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 1.0:
            # if trial has changed, end Routine now
            if hasattr(thisTrial_3, 'status') and thisTrial_3.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *countdown_text* updates
            
            # if countdown_text is starting this frame...
            if countdown_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                countdown_text.frameNStart = frameN  # exact frame index
                countdown_text.tStart = t  # local t and not account for scr refresh
                countdown_text.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(countdown_text, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'countdown_text.started')
                # update status
                countdown_text.status = STARTED
                countdown_text.setAutoDraw(True)
            
            # if countdown_text is active this frame...
            if countdown_text.status == STARTED:
                # update params
                pass
            
            # if countdown_text is stopping this frame...
            if countdown_text.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > countdown_text.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    countdown_text.tStop = t  # not accounting for scr refresh
                    countdown_text.tStopRefresh = tThisFlipGlobal  # on global time
                    countdown_text.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'countdown_text.stopped')
                    # update status
                    countdown_text.status = FINISHED
                    countdown_text.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=countdown,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                countdown.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if countdown.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in countdown.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "countdown" ---
        for thisComponent in countdown.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for countdown
        countdown.tStop = globalClock.getTime(format='float')
        countdown.tStopRefresh = tThisFlipGlobal
        thisExp.addData('countdown.stopped', countdown.tStop)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if countdown.maxDurationReached:
            routineTimer.addTime(-countdown.maxDuration)
        elif countdown.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-1.000000)
        # mark thisTrial_3 as finished
        if hasattr(thisTrial_3, 'status'):
            thisTrial_3.status = FINISHED
        # if awaiting a pause, pause now
        if trials_3.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            trials_3.status = STARTED
        thisExp.nextEntry()
        
    # completed 1 repeats of 'trials_3'
    trials_3.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "first_int2" ---
    # create an object to store info about Routine first_int2
    first_int2 = data.Routine(
        name='first_int2',
        components=[text_7],
    )
    first_int2.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from code_4
    noise2.play()
    # store start times for first_int2
    first_int2.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    first_int2.tStart = globalClock.getTime(format='float')
    first_int2.status = STARTED
    thisExp.addData('first_int2.started', first_int2.tStart)
    first_int2.maxDuration = 2
    # keep track of which components have finished
    first_int2Components = first_int2.components
    for thisComponent in first_int2.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "first_int2" ---
    thisExp.currentRoutine = first_int2
    first_int2.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 2.0:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        # is it time to end the Routine? (based on local clock)
        if tThisFlip > first_int2.maxDuration-frameTolerance:
            first_int2.maxDurationReached = True
            continueRoutine = False
        
        # *text_7* updates
        
        # if text_7 is starting this frame...
        if text_7.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_7.frameNStart = frameN  # exact frame index
            text_7.tStart = t  # local t and not account for scr refresh
            text_7.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_7, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_7.started')
            # update status
            text_7.status = STARTED
            text_7.setAutoDraw(True)
        
        # if text_7 is active this frame...
        if text_7.status == STARTED:
            # update params
            pass
        
        # if text_7 is stopping this frame...
        if text_7.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_7.tStartRefresh + 2-frameTolerance:
                # keep track of stop time/frame for later
                text_7.tStop = t  # not accounting for scr refresh
                text_7.tStopRefresh = tThisFlipGlobal  # on global time
                text_7.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_7.stopped')
                # update status
                text_7.status = FINISHED
                text_7.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=first_int2,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            first_int2.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if first_int2.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in first_int2.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "first_int2" ---
    for thisComponent in first_int2.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for first_int2
    first_int2.tStop = globalClock.getTime(format='float')
    first_int2.tStopRefresh = tThisFlipGlobal
    thisExp.addData('first_int2.stopped', first_int2.tStop)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if first_int2.maxDurationReached:
        routineTimer.addTime(-first_int2.maxDuration)
    elif first_int2.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-2.000000)
    thisExp.nextEntry()
    
    # set up handler to look after randomisation of conditions etc
    trials_4 = data.TrialHandler2(
        name='trials_4',
        nReps=1, 
        method='sequential', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions('block2_trials.csv'), 
        seed=None, 
        isTrials=True, 
    )
    thisExp.addLoop(trials_4)  # add the loop to the experiment
    thisTrial_4 = trials_4.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisTrial_4.rgb)
    if thisTrial_4 != None:
        for paramName in thisTrial_4:
            globals()[paramName] = thisTrial_4[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisTrial_4 in trials_4:
        trials_4.status = STARTED
        if hasattr(thisTrial_4, 'status'):
            thisTrial_4.status = STARTED
        currentLoop = trials_4
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisTrial_4.rgb)
        if thisTrial_4 != None:
            for paramName in thisTrial_4:
                globals()[paramName] = thisTrial_4[paramName]
        
        # --- Prepare to start Routine "block2" ---
        # create an object to store info about Routine block2
        block2 = data.Routine(
            name='block2',
            components=[block2_XO, press_block_2, fixation2],
        )
        block2.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        block2_XO.setText(stimulus)
        # create starting attributes for press_block_2
        press_block_2.keys = []
        press_block_2.rt = []
        _press_block_2_allKeys = []
        fixation2.setText('+')
        # Run 'Begin Routine' code from code_7
        thisExp.addData('noise_dB', block2_dB)
        thisExp.addData('block_num', 2)
        # store start times for block2
        block2.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        block2.tStart = globalClock.getTime(format='float')
        block2.status = STARTED
        thisExp.addData('block2.started', block2.tStart)
        block2.maxDuration = None
        # keep track of which components have finished
        block2Components = block2.components
        for thisComponent in block2.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "block2" ---
        thisExp.currentRoutine = block2
        block2.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisTrial_4, 'status') and thisTrial_4.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *block2_XO* updates
            
            # if block2_XO is starting this frame...
            if block2_XO.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                block2_XO.frameNStart = frameN  # exact frame index
                block2_XO.tStart = t  # local t and not account for scr refresh
                block2_XO.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(block2_XO, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'block2_XO.started')
                # update status
                block2_XO.status = STARTED
                block2_XO.setAutoDraw(True)
            
            # if block2_XO is active this frame...
            if block2_XO.status == STARTED:
                # update params
                pass
            
            # if block2_XO is stopping this frame...
            if block2_XO.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > block2_XO.tStartRefresh + stim_dur-frameTolerance:
                    # keep track of stop time/frame for later
                    block2_XO.tStop = t  # not accounting for scr refresh
                    block2_XO.tStopRefresh = tThisFlipGlobal  # on global time
                    block2_XO.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'block2_XO.stopped')
                    # update status
                    block2_XO.status = FINISHED
                    block2_XO.setAutoDraw(False)
            
            # *press_block_2* updates
            waitOnFlip = False
            
            # if press_block_2 is starting this frame...
            if press_block_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                press_block_2.frameNStart = frameN  # exact frame index
                press_block_2.tStart = t  # local t and not account for scr refresh
                press_block_2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(press_block_2, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'press_block_2.started')
                # update status
                press_block_2.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(press_block_2.clock.reset)  # t=0 on next screen flip
                win.callOnFlip(press_block_2.clearEvents, eventType='keyboard')  # clear events on next screen flip
            
            # if press_block_2 is stopping this frame...
            if press_block_2.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > press_block_2.tStartRefresh + trial_dur-frameTolerance:
                    # keep track of stop time/frame for later
                    press_block_2.tStop = t  # not accounting for scr refresh
                    press_block_2.tStopRefresh = tThisFlipGlobal  # on global time
                    press_block_2.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'press_block_2.stopped')
                    # update status
                    press_block_2.status = FINISHED
                    press_block_2.status = FINISHED
            if press_block_2.status == STARTED and not waitOnFlip:
                theseKeys = press_block_2.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
                _press_block_2_allKeys.extend(theseKeys)
                if len(_press_block_2_allKeys):
                    press_block_2.keys = _press_block_2_allKeys[0].name  # just the first key pressed
                    press_block_2.rt = _press_block_2_allKeys[0].rt
                    press_block_2.duration = _press_block_2_allKeys[0].duration
                    # was this correct?
                    if (press_block_2.keys == str(corrAns)) or (press_block_2.keys == corrAns):
                        press_block_2.corr = 1
                    else:
                        press_block_2.corr = 0
            
            # *fixation2* updates
            
            # if fixation2 is starting this frame...
            if fixation2.status == NOT_STARTED and t >= stim_dur-frameTolerance:
                # keep track of start time/frame for later
                fixation2.frameNStart = frameN  # exact frame index
                fixation2.tStart = t  # local t and not account for scr refresh
                fixation2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(fixation2, 'tStartRefresh')  # time at next scr refresh
                # update status
                fixation2.status = STARTED
                fixation2.setAutoDraw(True)
            
            # if fixation2 is active this frame...
            if fixation2.status == STARTED:
                # update params
                pass
            
            # if fixation2 is stopping this frame...
            if fixation2.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > fixation2.tStartRefresh + blank_dur-frameTolerance:
                    # keep track of stop time/frame for later
                    fixation2.tStop = t  # not accounting for scr refresh
                    fixation2.tStopRefresh = tThisFlipGlobal  # on global time
                    fixation2.frameNStop = frameN  # exact frame index
                    # update status
                    fixation2.status = FINISHED
                    fixation2.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=block2,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                block2.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if block2.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in block2.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "block2" ---
        for thisComponent in block2.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for block2
        block2.tStop = globalClock.getTime(format='float')
        block2.tStopRefresh = tThisFlipGlobal
        thisExp.addData('block2.stopped', block2.tStop)
        # check responses
        if press_block_2.keys in ['', [], None]:  # No response was made
            press_block_2.keys = None
            # was no response the correct answer?!
            if str(corrAns).lower() == 'none':
               press_block_2.corr = 1;  # correct non-response
            else:
               press_block_2.corr = 0;  # failed to respond (incorrectly)
        # store data for trials_4 (TrialHandler)
        trials_4.addData('press_block_2.keys',press_block_2.keys)
        trials_4.addData('press_block_2.corr', press_block_2.corr)
        if press_block_2.keys != None:  # we had a response
            trials_4.addData('press_block_2.rt', press_block_2.rt)
            trials_4.addData('press_block_2.duration', press_block_2.duration)
        # the Routine "block2" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        # mark thisTrial_4 as finished
        if hasattr(thisTrial_4, 'status'):
            thisTrial_4.status = FINISHED
        # if awaiting a pause, pause now
        if trials_4.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            trials_4.status = STARTED
        thisExp.nextEntry()
        
    # completed 1 repeats of 'trials_4'
    trials_4.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "done" ---
    # create an object to store info about Routine done
    done = data.Routine(
        name='done',
        components=[text_6],
    )
    done.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from code_5
    noise2.stop()
    # store start times for done
    done.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    done.tStart = globalClock.getTime(format='float')
    done.status = STARTED
    thisExp.addData('done.started', done.tStart)
    done.maxDuration = None
    # keep track of which components have finished
    doneComponents = done.components
    for thisComponent in done.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "done" ---
    thisExp.currentRoutine = done
    done.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 20.0:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_6* updates
        
        # if text_6 is starting this frame...
        if text_6.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_6.frameNStart = frameN  # exact frame index
            text_6.tStart = t  # local t and not account for scr refresh
            text_6.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_6, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_6.started')
            # update status
            text_6.status = STARTED
            text_6.setAutoDraw(True)
        
        # if text_6 is active this frame...
        if text_6.status == STARTED:
            # update params
            pass
        
        # if text_6 is stopping this frame...
        if text_6.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_6.tStartRefresh + 20-frameTolerance:
                # keep track of stop time/frame for later
                text_6.tStop = t  # not accounting for scr refresh
                text_6.tStopRefresh = tThisFlipGlobal  # on global time
                text_6.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_6.stopped')
                # update status
                text_6.status = FINISHED
                text_6.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=done,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            done.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if done.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in done.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "done" ---
    for thisComponent in done.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for done
    done.tStop = globalClock.getTime(format='float')
    done.tStopRefresh = tThisFlipGlobal
    thisExp.addData('done.stopped', done.tStop)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if done.maxDurationReached:
        routineTimer.addTime(-done.maxDuration)
    elif done.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-20.000000)
    thisExp.nextEntry()
    
    # mark experiment as finished
    endExperiment(thisExp, win=win)


def saveData(thisExp):
    """
    Save data from this experiment
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    filename = thisExp.dataFileName
    # these shouldn't be strictly necessary (should auto-save)
    thisExp.saveAsWideText(filename + '.csv', delim='auto')
    thisExp.saveAsPickle(filename)


def endExperiment(thisExp, win=None):
    """
    End this experiment, performing final shut down operations.
    
    This function does NOT close the window or end the Python process - use `quit` for this.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    """
    # stop any playback components
    if thisExp.currentRoutine is not None:
        for comp in thisExp.currentRoutine.getPlaybackComponents():
            comp.stop()
    if win is not None:
        # remove autodraw from all current components
        win.clearAutoDraw()
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed
        win.flip()
    # return console logger level to WARNING
    logging.console.setLevel(logging.WARNING)
    # mark experiment handler as finished
    thisExp.status = FINISHED
    # run any 'at exit' functions
    for fcn in runAtExit:
        fcn()
    logging.flush()


def quit(thisExp, win=None, thisSession=None):
    """
    Fully quit, closing the window and ending the Python process.
    
    Parameters
    ==========
    win : psychopy.visual.Window
        Window to close.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    thisExp.abort()  # or data files will save again on exit
    # make sure everything is closed down
    if win is not None:
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed before quitting
        win.flip()
        win.close()
    logging.flush()
    if thisSession is not None:
        thisSession.stop()
    # terminate Python process
    core.quit()


# if running this experiment as a script...
if __name__ == '__main__':
    # call all functions in order
    expInfo = showExpInfoDlg(expInfo=expInfo)
    thisExp = setupData(expInfo=expInfo)
    logFile = setupLogging(filename=thisExp.dataFileName)
    win = setupWindow(expInfo=expInfo)
    setupDevices(expInfo=expInfo, thisExp=thisExp, win=win)
    run(
        expInfo=expInfo, 
        thisExp=thisExp, 
        win=win,
        globalClock='float'
    )
    saveData(thisExp=thisExp)
    quit(thisExp=thisExp, win=win)
