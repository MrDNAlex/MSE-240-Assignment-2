from list.array_list import ArrayList
from dodgeball_player import DodgeballPlayer, name_map, score_map


class DodgeballManager:
    """ DodgeballManager
    A class to handle the main functionality of a one-sided Dodgeball game
    """


    def __init__(self, throwers : [str], dodgers : [str]):
        """ Constructor

        throwers: a Python list of thrower names (strings)
        dodgers: a Python list of dodger names (strings)
        """
        self._throwerList = ArrayList()
        self._dodgerList = ArrayList()
        self._benchList = ArrayList()
        
        if throwers is None:
            raise ValueError("The throwers list is None")
        
        if dodgers is None:
            raise ValueError("The dodgers list is None")
        
        if len(throwers) == 0:
            raise ValueError("The throwers list is Empty")
        
        if len(dodgers) == 0:
            raise ValueError("The dodgers list is Empty")

        for name in dodgers:
            self._dodgerList.append(DodgeballPlayer(name))
            
        for name in throwers:
            self._throwerList.append(DodgeballPlayer(name))

        # TODO: create and append players in respective lists


	###########################
	#    Boolean Accessors    #
	###########################

    def isThrower(self, name : str) -> bool:
        """ Returns True if a player named name is a thrower. """
        # TODO: complete the function
        return False

    def isActiveDodger(self, name : str) -> bool:
        """ Returns True if a player named name is an active dodger. """
        # TODO: complete the function
        return False

    def isBenchedPlayer(self, name : str) -> bool:
        """ Returns True if a player named name is a benched dodger. """
        # TODO: complete the function
        return False


	#########################
	#    Count Accessors    #
	#########################


    def nBenchedPlayers(self) -> int:
        """Returns the number of benched players."""
        # TODO: complete the function
        return -1

    def nActiveDodgers(self) -> int:
        """Returns the number of active dodgers."""
        # TODO: complete the function
        return -1


	####################
	#    Main Logic    #
	####################

    def dodge(self, throwerName : str, dodgerName : str):
        """ dodge
            Conducts the main logic for a dodged throw.

            throwerName: the name of the thrower
            dodgerName: the name of the successful dodger
        """
        # TODO: complete the function
        pass

    def hit(self, throwerName : str, dodgerName : str):
        """ hit
            Conducts the main logic for a successful throw.

            throwerName: the name of the successful thrower
            dodgerName: the name of the hit dodger
        """
        # TODO: complete the function
        pass

    def catchBall(self, throwerName : str, dodgerName : str, benchBackName : str = None):
        """ catchBall
            Conducts the main logic for a caught ball,
            which brings a player back from the bench.

            throwerName: the name of the thrower
            dodgerName: the name of the dodger who caught the ball
            benchBackName: the optional name of the dodger who caught the ball
        """
        # TODO: Complete the function
        pass

	#######################
	#    Main Printing    #
	#######################

    def printThrowers(self):
        """Prints the throwers to stdout."""
        # TODO: Complete the function
        pass

    def printDodgers(self):
        """Prints the dodgers to stdout."""
        # TODO: Complete the function
        pass

    def printBench(self):
        """Prints the benched players to stdout."""
        # TODO: Complete the function
        pass



	##########################
	#    Complex Printing    #
	##########################
    def printMVP(self):
        """Prints out the MVP(s) like a standard list (with scores)."""
        pass


    def printSortedScores(self):
        """Prints out the sorted scores from highest to lowest, one on each line."""
        # TODO: complete the function
        pass
        