from list.array_list import ArrayList
from dodgeball_player import DodgeballPlayer, name_map, score_map

# Alexandre Dufresne-Nappert
# 20948586
# Assignment 2 : Dodgeball Manager
# Nov 06 2025
# My Implementation of the DodgeBall Manager class for Assignment 2
# You can use this class to initialize a new DodgeBall Manager combined with the dodgeball_main.py file
# to simulate a dodgeball game through the terminal
# This class performs the basic mechanics of the custom dodgeball game and 
# exposes custom printing methods to display the games status


class DodgeballManager:
    """DodgeballManager
    A class to handle the main functionality of a one-sided Dodgeball game
    """

    def __init__(self, throwers: [str], dodgers: [str]):
        """Constructor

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

    def isThrower(self, name: str) -> bool:
        """Returns True if a player named name is a thrower."""
        # Use the Given find index by value function
        index = self._throwerList.find_index_byvalue(
            name, lambda thrower: thrower.get_name()
        )

        if index == -1:
            return False

        return True

    def isActiveDodger(self, name: str) -> bool:
        """Returns True if a player named name is an active dodger."""
        # Use the Given find index by value function
        index = self._dodgerList.find_index_byvalue(
            name, lambda dodger: dodger.get_name()
        )

        if index == -1:
            return False

        return True

    def isBenchedPlayer(self, name: str) -> bool:
        """Returns True if a player named name is a benched dodger."""
        # Use the Given find index by value function
        index = self._benchList.find_index_byvalue(
            name, lambda benchy: benchy.get_name()
        )

        if index == -1:
            return False

        return True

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

    def dodge(self, throwerName: str, dodgerName: str):
        """dodge
        Conducts the main logic for a dodged throw.

        throwerName: the name of the thrower
        dodgerName: the name of the successful dodger
        """
        # Check if Thrower or Dodger is None or Empty
        if throwerName is None or throwerName.strip().__len__() == 0:
            raise ValueError("Thrower name should not be None or empty")

        if dodgerName is None or dodgerName.strip().__len__() == 0:
            raise ValueError("Dodger name should not be None or empty")

        # Find the Dodger within the List and Save it's index, raise error if not present
        dodgerIndex: int = self._dodgerList.find_index_byvalue(
            dodgerName, lambda dodger: dodger.get_name()
        )

        if dodgerIndex == -1:
            raise ValueError("The Dodger is not Present")

        # Find the Thrower within the List
        throwerIndex: int = self._throwerList.find_index_byvalue(
            throwerName, lambda thrower: thrower.get_name()
        )

        if throwerIndex == -1:
            raise ValueError("The Thrower is not Present")

        # Increment the Dodgers Score
        self._dodgerList.get(dodgerIndex).increment_score()

    def hit(self, throwerName: str, dodgerName: str):
        """hit
        Conducts the main logic for a successful throw.

        throwerName: the name of the successful thrower
        dodgerName: the name of the hit dodger
        """
        # Check if Thrower or Dodger is None or Empty
        if throwerName is None or throwerName.strip().__len__() == 0:
            raise ValueError("Thrower name should not be None or empty")

        if dodgerName is None or dodgerName.strip().__len__() == 0:
            raise ValueError("Dodger name should not be None or empty")

        # Find the Dodger within the List and Save it's index, raise error if not present
        dodgerIndex: int = self._dodgerList.find_index_byvalue(
            dodgerName, lambda dodger: dodger.get_name()
        )

        if dodgerIndex == -1:
            raise ValueError("The Dodger is not Present")

        # Find the Thrower within the List
        throwerIndex: int = self._throwerList.find_index_byvalue(
            throwerName, lambda thrower: thrower.get_name()
        )

        if throwerIndex == -1:
            raise ValueError("The Thrower is not Present")

        # Increment the Throwers Score
        self._throwerList.get(throwerIndex).increment_score()

        # Add the dodger to the bench list and remove it from dodger list
        self._benchList.append(self._dodgerList.get(dodgerIndex))
        self._dodgerList.remove(dodgerIndex)

    def catchBall(self, throwerName: str, dodgerName: str, benchBackName: str = None):
        """catchBall
        Conducts the main logic for a caught ball,
        which brings a player back from the bench.

        throwerName: the name of the thrower
        dodgerName: the name of the dodger who caught the ball
        benchBackName: the optional name of the dodger who caught the ball
        """
        # Check if Thrower or Dodger is None or Empty
        if throwerName is None or throwerName.strip().__len__() == 0:
            raise ValueError("Thrower name should not be None or empty")

        if dodgerName is None or dodgerName.strip().__len__() == 0:
            raise ValueError("Dodger name should not be None or empty")

        # Check if benchy name is empty only if the name is not None
        if benchBackName is not None:
            if benchBackName.strip().__len__() == 0:
                raise ValueError("Benchy name should not be None or empty")

        # Find the Dodger within the List and Save it's index, raise error if not present
        dodgerIndex: int = self._dodgerList.find_index_byvalue(
            dodgerName, lambda dodger: dodger.get_name()
        )

        if dodgerIndex == -1:
            raise ValueError("The Dodger is not Present in the list")

        # Find the Thrower within the List
        throwerIndex: int = self._throwerList.find_index_byvalue(
            throwerName, lambda thrower: thrower.get_name()
        )

        if throwerIndex == -1:
            raise ValueError("The Thrower is not Present in the list")

        # Find the Thrower within the List
        benchyIndex: int = self._benchList.find_index_byvalue(
            benchBackName, lambda benchy: benchy.get_name()
        )

        if benchyIndex == -1 and benchBackName is not None:
            raise ValueError("The Benchy is not Present in the list")

        # Increase catchers score and add the player back to dodgers after the catcher
        self._dodgerList.get(dodgerIndex).increment_score()

        if benchyIndex != -1 and benchBackName is not None:
            self._dodgerList.insert(dodgerIndex + 1, self._benchList.get(benchyIndex))
            self._benchList.remove(benchyIndex)

    #######################
    #    Main Printing    #
    #######################

    def printThrowers(self):
        """Prints the throwers to stdout."""

        if self._throwerList.length() == 0:
            print("Empty")
            return

        throwerPrint = ""
        
        for i in range(self._throwerList.length() - 1):
            thrower: DodgeballPlayer = self._throwerList.get(i)
            throwerPrint += f"{thrower.get_name()} {thrower.get_score()}, "
            
        lastThrower : DodgeballPlayer = self._throwerList.get(self._throwerList.length() - 1)
        throwerPrint += f"{lastThrower.get_name()} {lastThrower.get_score()}"
        
        print(throwerPrint)

    def printDodgers(self):
        """Prints the dodgers to stdout."""

        if self._dodgerList.length() == 0:
            print("Empty")
            return

        dodgerPrint = ""
        
        for i in range(self._dodgerList.length() - 1):
            dodger: DodgeballPlayer = self._dodgerList.get(i)
            dodgerPrint += f"{dodger.get_name()} {dodger.get_score()}, "
            
        lastDodger : DodgeballPlayer = self._dodgerList.get(self._dodgerList.length() - 1)
        dodgerPrint += f"{lastDodger.get_name()} {lastDodger.get_score()}"
        
        print(dodgerPrint)

    def printBench(self):
        """Prints the benched players to stdout."""

        if self._benchList.length() == 0:
            print("Empty")
            return

        benchPrint = ""
        
        for i in range(self._benchList.length() - 1):
            benchy: DodgeballPlayer = self._benchList.get(i)
            benchPrint += f"{benchy.get_name()} {benchy.get_score()}, "
            
        lastBenchy : DodgeballPlayer = self._benchList.get(self._benchList.length() - 1)
        benchPrint += f"{lastBenchy.get_name()} {lastBenchy.get_score()}"
        
        print(benchPrint)

    ##########################
    #    Complex Printing    #
    ##########################
    def printMVP(self):
        """Prints out the MVP(s) like a standard list (with scores)."""

        # Add all Players to 1 Array List
        players = ArrayList()

        for i in range(self._throwerList.length()):
            players.append(self._throwerList.get(i))

        for i in range(self._dodgerList.length()):
            players.append(self._dodgerList.get(i))

        for i in range(self._benchList.length()):
            players.append(self._benchList.get(i))

        # Sort the List
        players.sort(lambda player: player.get_score(), True)

        # Get Max Score and Start List
        maxScore = players.get(0).get_score()
        maxScorers = ArrayList()

        # Get MVP Scorers
        for i in range(players.length()):
            player: DodgeballPlayer = players.get(i)
            if player.get_score() == maxScore:
                maxScorers.append(player)
        
        # Create Print List
        mvpPrint =""
        
        for i in range(maxScorers.length()-1):
            player: DodgeballPlayer = maxScorers.get(i)
            mvpPrint += f"{player.get_name()} {player.get_score()}"

        lastMVP : DodgeballPlayer = maxScorers.get(maxScorers.length() - 1)
        mvpPrint += f"{lastMVP.get_name()} {lastMVP.get_score()}"

        # Print the List
        print(mvpPrint)

    def printSortedScores(self):
        """Prints out the sorted scores from highest to lowest, one on each line."""
        players = ArrayList()

        for i in range(self._throwerList.length()):
            players.append(self._throwerList.get(i))

        for i in range(self._dodgerList.length()):
            players.append(self._dodgerList.get(i))

        for i in range(self._benchList.length()):
            players.append(self._benchList.get(i))

        players.sort(lambda player: player.get_score(), True)

        for i in range(players.length()):
            player: DodgeballPlayer = players.get(i)
            print(f"{player.get_name()} {player.get_score()}")
