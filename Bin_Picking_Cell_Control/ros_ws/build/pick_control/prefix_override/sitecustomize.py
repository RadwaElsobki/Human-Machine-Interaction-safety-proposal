import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/radwa/Documents/Bin_Picking_Cell_Control/ros_ws/install/pick_control'
