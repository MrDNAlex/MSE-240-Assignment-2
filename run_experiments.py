# run_experiments.pyt
#
# Author: Alexandre Dufresne-Nappert
# Student ID: 20948586
# Email: a3dufres@uwaterloo.ca
#
# Use this program to run experiments and time methods that you implement
# Commenting can be light in this file
# Based on code by Oliver Schneider


import time
import random
import matplotlib.pyplot as plt
from dodgeball_manager import DodgeballManager
from list.array_list import ArrayList
from list.linked_list import LinkedList




# Sorting experiments
def exp1_arraylist_sort():
    SIZE = 5000
    STEP = SIZE // 20 # 20 evenly sampled sizes

     # Initialize Lists to store plotting data
    steps = []
    timesSort = []

    # print header
    print(f"n|Sort Time (ms)")
    
    # create arrays of size n
    for n in range(0, SIZE, STEP):

        steps.append(n)
        
        # create random array list of size n
        a = ArrayList()
        for i in range(n):
            # random integer between -1000 and 1000
            a.append(random.randint(-1000,1000))

        # setup timing
        start_time_s = time.time()
        
        # sort
        a.sort()

        # end time (should be immediately following the action)
        end_time_s = time.time()
        
        # print out recorded time in ms
        d_time_s = end_time_s - start_time_s
        d_time_ms = d_time_s * 1000
        timesSort.append(d_time_ms)
        print(f"{n}|{d_time_ms}")
        
    plt.figure(figsize=(16, 10))
    plt.plot(steps, timesSort, 'o-', label="ArrayList Sort")
    plt.xlabel("ArrayList Size")
    plt.ylabel("Time (ms)")
    plt.title("Count Accessors Time vs ArrayList Size N")
    plt.legend()
    plt.grid(True)
    plt.savefig("EXP1_ArrayList.png")
    #plt.show()
         
         
# experiment with DodgeballManager "isThrower" method
def exp2_dm_boolAccessors():
    SIZE = 10000
    STEP = SIZE // 100 # 100 samples
    
    # Initialize Lists to store plotting data
    steps = []
    timesThrower = []
    timesDodger = []

    # make a thrower list
    thrower_list = []
    dodger_list = []
    for i in range(0,SIZE):
        thrower_list.append(str(i))
        dodger_list.append(str(i))

    # create DodgeballManagers
    dm = DodgeballManager(thrower_list, dodger_list)

    # test time for every 10 indices
    #print the header
    print("Index|isThrower Time (ms)")
    for i in range(0,SIZE, STEP):
        steps.append(i)
        
        start_time_s = time.time()
        dm.isThrower(str(i))
        end_time_s = time.time()
        d_time_s = end_time_s - start_time_s
        d_time_ms = d_time_s * 1000
        
        timesThrower.append(d_time_ms)
        print(f"{i}|{d_time_ms}")
        
        start_time_s = time.time()
        dm.isActiveDodger(str(i))
        end_time_s = time.time()
        d_time_s = end_time_s - start_time_s
        d_time_ms = d_time_s * 1000
        timesDodger.append(d_time_ms)

    plt.figure(figsize=(16, 10))
    plt.plot(steps, timesThrower, 'o-', label="isThrower")
    plt.plot(steps, timesDodger, 'o-', label="isActiveDodger")
    plt.xlabel("ArrayList Size")
    plt.ylabel("Time (ms)")
    plt.title("Boolean Accessor Time vs ArrayList Size N")
    plt.legend()
    plt.grid(True)
    plt.savefig("EXP2.png")
    #plt.show()
    
def exp3_dm_countAccessors():
    SIZE = 10000
    STEP = SIZE // 100 # 100 samples
    
    # Initialize Lists to store plotting data
    steps = []
    timesnActive = []
    timesnBenched = []

    # make a thrower list
    thrower_list = []
    dodger_list = []
    for i in range(0,SIZE):
        thrower_list.append(str(i))
        dodger_list.append(str(i))

    # create DodgeballManagers
    dm = DodgeballManager(thrower_list, dodger_list)

    # test time for every 10 indices
    #print the header
    print("Index|nActiveDodgers Time (ms)")
    for i in range(0,SIZE, STEP):
        steps.append(i)
        
        start_time_s = time.time()
        dm.nActiveDodgers()
        end_time_s = time.time()
        d_time_s = end_time_s - start_time_s
        d_time_ms = d_time_s * 1000
        
        timesnActive.append(d_time_ms)
        print(f"{i}|{d_time_ms}")
        
        start_time_s = time.time()
        dm.nBenchedPlayers()
        end_time_s = time.time()
        d_time_s = end_time_s - start_time_s
        d_time_ms = d_time_s * 1000
        
        timesnBenched.append(d_time_ms)

    plt.figure(figsize=(16, 10))
    plt.plot(steps, timesnActive, 'o-', label="nActiveDodgers")
    plt.plot(steps, timesnBenched, 'o-', label="nBenchedPlayers")
    plt.xlabel("ArrayList Size")
    plt.ylabel("Time (ms)")
    plt.title("Count Accessors Time vs ArrayList Size N")
    plt.legend()
    plt.grid(True)
    plt.savefig("EXP3.png")
    #plt.show()

    
def exp4_dm_mainLogic():
    SIZE = 100000
    STEP = SIZE // 100 # 100 samples
    
    # Initialize Lists to store plotting data
    steps = []
    timesDodge = []
    timesCatch = []
    timesHit = []

    # make a thrower list
    thrower_list = []
    dodger_list = []
    for i in range(0,SIZE):
        thrower_list.append(str(i))
        dodger_list.append(str(i))

    # test time for every 10 indices
    #print the header
    print("Index|MainLogic Time (ms)")
    for i in range(1,SIZE, STEP):
        dm = DodgeballManager(thrower_list, dodger_list)
        steps.append(i)
        
        start_time_s = time.time()
        dm.dodge(str(i), str(i))
        end_time_s = time.time()
        d_time_s = end_time_s - start_time_s
        d_time_ms = d_time_s * 1000
        
        timesDodge.append(d_time_ms)
        print(f"{i}|{d_time_ms}")
        
        start_time_s = time.time()
        dm.hit(str(i), str(i))
        end_time_s = time.time()
        d_time_s = end_time_s - start_time_s
        d_time_ms = d_time_s * 1000
        
        timesHit.append(d_time_ms)
        print(f"{i}|{d_time_ms}")
        
        start_time_s = time.time()
        dm.catchBall(str(i), str(i-1), str(i))
        end_time_s = time.time()
        d_time_s = end_time_s - start_time_s
        d_time_ms = d_time_s * 1000
        
        timesCatch.append(d_time_ms)
        print(f"{i}|{d_time_ms}")

    plt.figure(figsize=(16, 10))
    plt.plot(steps, timesHit, 'o-', label="Hit")
    plt.plot(steps, timesDodge, 'o-', label="Dodge")
    plt.plot(steps, timesCatch, 'o-', label="CatchBall")
    plt.xlabel("ArrayList Size")
    plt.ylabel("Time (ms)")
    plt.title("Main Logic Time vs ArrayList Size N")
    plt.legend()
    plt.grid(True)
    plt.savefig("EXP4_10x.png")
    #plt.show()
    
def exp5_dm_mainPrinting():
    SIZE = 10000
    STEP = SIZE // 100 # 100 samples
    
    # Initialize Lists to store plotting data
    steps = []
    timesDodgers = []
    timesThrowers = []
    timesBenchys = []

    # test time for every 10 indices
    #print the header
    print("Index|MainPrinting Time (ms)")
    for i in range(1,SIZE, STEP):
        # make a thrower list
        thrower_list = []
        dodger_list = []
        for i in range(0,i):
            thrower_list.append(str(i))
            dodger_list.append(str(i))
        
        dm = DodgeballManager(thrower_list, dodger_list)
        steps.append(i)
        
        start_time_s = time.time()
        dm.printDodgers()
        end_time_s = time.time()
        d_time_s = end_time_s - start_time_s
        d_time_ms = d_time_s * 1000
        
        timesDodgers.append(d_time_ms)
        print(f"{i}|{d_time_ms}")
        
        start_time_s = time.time()
        dm.printThrowers()
        end_time_s = time.time()
        d_time_s = end_time_s - start_time_s
        d_time_ms = d_time_s * 1000
        
        timesThrowers.append(d_time_ms)
        print(f"{i}|{d_time_ms}")
        
        start_time_s = time.time()
        dm.printBench()
        end_time_s = time.time()
        d_time_s = end_time_s - start_time_s
        d_time_ms = d_time_s * 1000
        
        timesBenchys.append(d_time_ms)
        print(f"{i}|{d_time_ms}")

    plt.figure(figsize=(16, 10))
    plt.plot(steps, timesDodgers, 'o-', label="printDodgers")
    plt.plot(steps, timesThrowers, 'o-', label="printThrowers")
    plt.plot(steps, timesBenchys, 'o-', label="printBench")
    plt.xlabel("ArrayList Size")
    plt.ylabel("Time (ms)")
    plt.title("Main Printing Time vs ArrayList Size N")
    plt.legend()
    plt.grid(True)
    plt.savefig("EXP5.png")
    #plt.show()
    
def exp6_dm_complexPrinting():
    SIZE = 1000
    STEP = SIZE // 100 # 100 samples
    
    # Initialize Lists to store plotting data
    steps = []
    timesMVP = []
    timesSorted = []

    # test time for every 10 indices
    #print the header
    print("Index|MainPrinting Time (ms)")
    for i in range(2,SIZE, STEP):
        # make a thrower list
        thrower_list = []
        dodger_list = []
        for i in range(0,i):
            thrower_list.append(str(i))
            dodger_list.append(str(SIZE+i))
        
        dm = DodgeballManager(thrower_list, dodger_list)
        
        for j in range(2, i):
            for k in range(0, random.randint(0, 15)):
                #print("AssigningScore")
                dm.dodge(str(j), str(SIZE+j))
                dm.hit(str(j), str(SIZE+j-1))
                dm.catchBall(str(j), str(SIZE+j-2), str(SIZE+j-1))
        
        steps.append(i)
        
        start_time_s = time.time()
        dm.printMVP()
        end_time_s = time.time()
        d_time_s = end_time_s - start_time_s
        d_time_ms = d_time_s * 1000
        
        timesMVP.append(d_time_ms)
        print(f"{i}|{d_time_ms}")
        
        start_time_s = time.time()
        dm.printSortedScores()
        end_time_s = time.time()
        d_time_s = end_time_s - start_time_s
        d_time_ms = d_time_s * 1000
        
        timesSorted.append(d_time_ms)
        print(f"{i}|{d_time_ms}")
        
    plt.figure(figsize=(16, 10))
    plt.plot(steps, timesMVP, 'o-', label="printMVP")
    plt.plot(steps, timesSorted, 'o-', label="printSortedScores")
    plt.xlabel("ArrayList Size")
    plt.ylabel("Time (ms)")
    plt.title("Complex Printing Time vs ArrayList Size N")
    plt.legend()
    plt.grid(True)
    plt.savefig("EXP6.png")
    #plt.show()

if __name__ == "__main__":
    # call experiments here
    # comment out when done

    exp1_arraylist_sort()
    #exp2_dm_boolAccessors()
    #exp3_dm_countAccessors()
    #exp4_dm_mainLogic()
    #exp5_dm_mainPrinting()
    #exp6_dm_complexPrinting()