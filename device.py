class Device:
    """The Device class (only object)"""

    def __init__(self)->None:
        """Method to set new devices status to off"""
        self.__status = False

    def power(self)-> None:
        """Method set device status = on or off"""
        self.__status = not self.__status

    def get_status(self)-> bool:
        """Method to get the power status of device, returns True if on, False if off"""
        return self.__status
