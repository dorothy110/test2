import numpy as np
from scipy.spatial.transform import Rotation as R # you might find this useful for calculating the error
from kinematic_helpers import *
    

def getDesiredRobotCommand(tt, desired_pose, current_q):
    # tt: current simulation timestep
    # desired_pose: a list of six for the desired position (3) and desired exponential coordinates (3)
    # current q is the list of six joint angles: initially the current six joint angles, and then the last commanded joint angles after that
    # a timestep is 0.016s (62.5 Hz)

    # write your code here...
    # you should return a six-element list of the joint angles in radians

    # your goal is to program the inverse kinematics so the 
    # robot tracks the red circle to trace a W using the Newton-Raphson method
    
    # you are provided with the desired_pose
    # you do not need to use tt in this assignment
    
    # you have been provided with kinematic helper functions
    # for each one of the robot transforms. You can use these to form the
    # Jacobian. Note, the first z-axis in the jacobian should be for the identity
    # matrix (the first joint rotates about the z-axis). If you start with T01, you
    # will miss the first Jacobian component!
    
    # you are welcome to break it down with as many helper functions as necessary
    # you do not need to analytically solve for each entry of the Jacobian matrix.

    # replace this with your IK solution! :)
    q = [0,0,0,0,0,0]
    return q
   