from PyQt6.QtWidgets import *
from gui import *
from television import *


# note to self: gui first (designer -> pyuic6 -> gui.py), then this
# QMainWindow = actual window, Ui_MainWindow = my layout
# names gotta match designer or it breaks
class Logic(QMainWindow, Ui_MainWindow):  # AI suggestion/help - built on my lab code
    """Connects the remote window to the Television object"""

    def __init__(self)-> None:
        """Method to set up the window, make the tv, and connect the buttons"""
        super().__init__()
        self.setupUi(self)
        self.__tv = Television()

        # note to self: clicked/connect come from pyqt, lambda so it only runs on click
        self.button_power.clicked.connect(lambda: self.power())
        self.button_channel_up.clicked.connect(lambda: self.channel_up())
        self.button_channel_down.clicked.connect(lambda: self.channel_down())
        self.button_volume_up.clicked.connect(lambda: self.volume_up())
        self.button_volume_down.clicked.connect(lambda: self.volume_down())
        self.button_mute.clicked.connect(lambda: self.mute())
        self.button_go.clicked.connect(lambda: self.go_to_channel())

        self.update_display()

    def power(self)-> None:
        """Method to turn the tv on or off and clear the message"""
        self.__tv.power()
        self.label_message.setText("")
        self.update_display()

    def channel_up(self)-> None:
        """Method to go up one channel"""
        self.__tv.channel_up()
        self.refresh()

    def channel_down(self)-> None:
        """Method to go down one channel"""
        self.__tv.channel_down()
        self.refresh()

    def volume_up(self)-> None:
        """Method to raise the volume"""
        self.__tv.volume_up()
        self.refresh()

    def volume_down(self)-> None:
        """Method to lower the volume"""
        self.__tv.volume_down()
        self.refresh()

    def mute(self)-> None:
        """Method to mute or unmute"""
        self.__tv.mute()
        self.refresh()

    def refresh(self)-> None:
        """Method to warn if the tv is off, then update the screen"""
        if self.__tv.get_status():
            self.label_message.setText("")
        else:
            self.label_message.setText("Turn the TV on first")
        self.update_display()

    def go_to_channel(self)-> None:
        """Method to jump to the channel typed in the box, or show an error"""
        if not self.__tv.get_status():
            self.label_message.setText("Turn the TV on first")
            return

        try:
            channel = int(self.input_channel.text().strip())
            if not self.__tv.set_channel(channel):
                raise ValueError
        except ValueError:
            self.label_message.setText(f"Enter a channel from {Television.MIN_CHANNEL} to {Television.MAX_CHANNEL}")
            return

        self.input_channel.clear()
        self.label_message.setText("")
        self.update_display()

    def update_display(self)-> None:  # AI suggestion/help - redraws everything from the tv object so the screen never gets out of sync
        """Method to show the channel, volume bar, and mute button text from the tv"""
        on = self.__tv.get_status()
        muted = self.__tv.get_muted()

        self.label_screen.setText(f"Channel {self.__tv.get_channel()}" if on else "OFF")
        self.progress_volume.setValue(self.__tv.get_volume() if on and not muted else 0)
        self.button_mute.setText("Unmute" if on and muted else "Mute")
