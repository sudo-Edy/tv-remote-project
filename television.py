from device import Device

class Television(Device):
    """The device that can be muted and have its volume changed"""
    MIN_VOLUME = 0
    MAX_VOLUME = 10
    MIN_CHANNEL = 0
    MAX_CHANNEL = 5

    def __init__(self)-> None:
        """Method to set a new tv to off, unmuted, lowest channel, lowest volume"""
        # Device's __init__, so the tv starts off
        super().__init__()
        self.__muted = False
        self.__volume = Television.MIN_VOLUME
        self.__channel = Television.MIN_CHANNEL

    def mute(self)-> None:
        """Method to mute or unmute the tv (only when on)"""
        if self.get_status():
            self.__muted = not self.__muted

    def channel_up(self)-> None:
        """Method to go up one channel, wraps back to the lowest channel"""
        if self.get_status():
            if self.__channel == Television.MAX_CHANNEL:
                self.__channel = Television.MIN_CHANNEL
            else:
                self.__channel += 1

    def channel_down(self)-> None:
        """Method to go down one channel, wraps to the highest channel"""
        if self.get_status():
            if self.__channel == Television.MIN_CHANNEL:
                self.__channel = Television.MAX_CHANNEL
            else:
                self.__channel -= 1

    def volume_up(self)-> None:
        """Method to unmute and raise the volume by 1, stops at the max"""
        if self.get_status():
            self.__muted = False
            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1

    def volume_down(self)-> None:
        """Method to unmute and lower the volume by 1, stops at the minimum"""
        if self.get_status():
            self.__muted = False
            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1

    def get_muted(self)-> bool:
        """Method to get the mute status, returns True if muted, False if not"""
        return self.__muted

    def get_channel(self)-> int:
        """Method to get the current channel, returns the channel number"""
        return self.__channel

    def get_volume(self)-> int:
        """Method to get the current volume, returns the volume level"""
        return self.__volume

    def set_channel(self, channel: int)-> bool:
        """Method to jump straight to the given channel (only when on)
        returns True if changed, False if the tv is off or the channel is out of range"""
        if not self.get_status() or not Television.MIN_CHANNEL <= channel <= Television.MAX_CHANNEL:  # AI suggestion/help - checks MIN <= channel <= MAX in one line so out-of-range channels are refused
            return False
        self.__channel = channel
        return True

    def __str__(self)-> str:
        """Method to show the tv details, returns the power status, channel, and volume (0 when muted)"""
        volume = Television.MIN_VOLUME if self.__muted else self.__volume
        return f"Power = {self.get_status()}, Channel = {self.__channel}, Volume = {volume}"
