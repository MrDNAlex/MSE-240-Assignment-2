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

	###########################
	#    Boolean Accessors    #
	###########################

    def isThrower(self, name : str) -> bool:
        """ Returns True if a player named name is a thrower. """
        
        for i in range(self._throwerList.length()):
            thrower : DodgeballPlayer = self._throwerList.get(i)
            if thrower.get_name() == name:
                return True
    
        return False

    def isActiveDodger(self, name : str) -> bool:
        """ Returns True if a player named name is an active dodger. """
        
        for i in range(self._dodgerList.length()):
            dodger : DodgeballPlayer = self._dodgerList.get(i)
            if dodger.get_name() == name:
                return True
    
        return False

    def isBenchedPlayer(self, name : str) -> bool:
        """ Returns True if a player named name is a benched dodger. """
        
        for i in range(self._benchList.length()):
            benchy : DodgeballPlayer = self._benchList.get(i)
            if benchy.get_name() == name:
                return True
    
        return False

	#########################
	#    Count Accessors    #
	#########################

    def nBenchedPlayers(self) -> int:
        """Returns the number of benched players."""
        return self._benchList.length()

    def nActiveDodgers(self) -> int:
        """Returns the number of active dodgers."""
        return self._dodgerList.length()

	####################
	#    Main Logic    #
	####################

    def dodge(self, throwerName : str, dodgerName : str):
        """ dodge
            Conducts the main logic for a dodged throw.

            throwerName: the name of the thrower
            dodgerName: the name of the successful dodger
        """
        # Check if Thrower or Dodger is None or Empty
        if throwerName is None or throwerName.strip().__len__() == 0:
            raise ValueError("Thrower name should not be None or empty")
        
        if dodgerName is None or dodgerName.strip().__len__() == 0:
            raise ValueError("Dodger name should not be None or empty")
        
        # Find the Dodger within the List and Save the reference to it, throw if not present
        dodgerIndex : int = -1
        
        for i in range(self._dodgerList.length()):
            dodger : DodgeballPlayer = self._dodgerList.get(i)
            if dodger.get_name() == dodgerName:
                dodgerIndex = i
                break
                
        if dodgerIndex == -1:
            raise ValueError("The Dodger is not Present")
        
        # Find the Thrower within the List
        throwerIndex : int = -1
        
        for i in range(self._throwerList.length()):
            thrower : DodgeballPlayer = self._throwerList.get(i)
            if thrower.get_name() == throwerName:
                throwerIndex = i
                break
                
        if throwerIndex == -1:
            raise ValueError("The Thrower is not Present")
        
        # Increment the Dodgers Score
        self._dodgerList.get(i).increment_score()
        
    def hit(self, throwerName : str, dodgerName : str):
        """ hit
            Conducts the main logic for a successful throw.

            throwerName: the name of the successful thrower
            dodgerName: the name of the hit dodger
        """
        
        # Check if Thrower or Dodger is None or Empty
        if throwerName is None or throwerName.strip().__len__() == 0:
            raise ValueError("Thrower name should not be None or empty")
        
        if dodgerName is None or dodgerName.strip().__len__() == 0:
            raise ValueError("Dodger name should not be None or empty")
        
        # Find the Dodger within the List and Save the reference to it, throw if not present
        dodgerPlayer : DodgeballPlayer = None
        
        for i in range(self._dodgerList.length()):
            dodger : DodgeballPlayer = self._dodgerList.get(i)
            if dodger.get_name() == dodgerName:
                dodgerPlayer = dodger
                break
                
        if dodgerPlayer is None:
            raise ValueError("The Dodger is not Present")
        
        # Find the Thrower within the List
        throwerPlayer : DodgeballPlayer = False
        
        for i in range(self._throwerList.length()):
            thrower : DodgeballPlayer = self._throwerList.get(i)
            if thrower.get_name() == throwerName:
                throwerPlayer = thrower
                break
                
        if throwerPlayer is None:
            raise ValueError("The Thrower is not Present")
        
        # Increment the Throwers Score
        throwerPlayer.increment_score()
        
        self._benchList.append(dodgerPlayer)
        #self._dodgerList.rem
        
        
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
        
        if self._throwerList.length() == 0:
            print("Empty")
            return
        
        throwers = []
        
        for i in range(self._throwerList.length()-1):
            thrower : DodgeballPlayer = self._throwerList.get(i)
            throwers.append(f"{thrower.get_name()} {thrower.get_score()}")
            
        print(", ".join(throwers))
        
    def printDodgers(self):
        """Prints the dodgers to stdout."""

        if self._dodgerList.length() == 0:
            print("Empty")
            return
        
        dodgers = []
        
        for i in range(self._dodgerList.length()-1):
            dodger : DodgeballPlayer = self._dodgerList.get(i)
            dodgers.append(f"{dodger.get_name()} {dodger.get_score()}")
            
        print(", ".join(dodgers))

    def printBench(self):
        """Prints the benched players to stdout."""
        
        if self._benchList.length() == 0:
            print("Empty")
            return
        
        benched = []
        
        for i in range(self._benchList.length()-1):
            benchy : DodgeballPlayer = self._benchList.get(i)
            benched.append(f"{benchy.get_name()} {benchy.get_score()}")
            
        print(", ".join(benched))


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
        