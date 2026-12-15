
# `gr-LiDAR`: For real-time edge-cloud inference on LiDAR point clouds  

Need to transport LiDAR or other sensor data wirelessley and process it on the edge? `gr-LiDAR` is here for you! This work is associated with a [paper](https://events.gnuradio.org/event/28/contributions/872/attachments/271/715/Hermtein_GRCon26_gr-lidar.pdf) and talk given at GNU Radio Conference 2026. If you use our code, please cite us:

> K. Hermstein and G. Zussman. “Real-Time LiDAR Data Transmission to the Edge over mmWave”, In Proc. GNU Radio Conference’26, Raleigh, NC, Sept. 2026.

The talk can be found [here](https://www.youtube.com/live/atQRbQlTdZk?si=J1Cz03fh6JvPWfz3&t=6200) along with a [video demo](https://www.youtube.com/watch?v=xDvC7DUvTg8) of the full system.
![proposed_system](./Images/intersection_annotated.png)

## Features

* An OOT module for transmitting and receiving data over OFDM
* An additional block for translating received data into a standard format
* A Python script to visualize the received LiDAR data in a point cloud
* A C++ API for running real-time object detection with PointPillars on the LiDAR point cloud on NVIDIA GPUs
* A Python script to invoke the C++ API to plot the point cloud along with bounding boxes on detected objects

![The full suite of blocks](./Images/highlighted_lidar_flowgraph.png)

## Getting Started

To use `gr-LiDAR` on your systsem, follow the steps below

### Prerequisites

The following must be installed to use the OOT module

* GNU Radio
* Volk, Eigen, FFTW (Probably already installed if you have GNU Radio)

To also run the real time visualization scripts you will need

* OpenGL
* PyQT
* matplotlib

To run the object detection (which is still be standardized for other users) you will need

* CUDA
* CudaDNN

### Instructions

#### Building the OOT Module

1. Clone the repo `git clone` [https://github.com/khermstein/gr-lidar](https://github.com/khermstein/gr-lidar)
2. Navigate to the repo root `cd gr-lidar`
2. Build the module `mkdir build; cd build; cmake ..; make -j<jobs>; sudo make install; sudo ldconfig;`

#### Visualizing

Visualization is performed in a separate Python application due to the existing multi-threaded design of GNU Radio and for more seamless integration with GPU processing for object detection. We will work towards integrating this all within the OOT module in the future. 

1. Create your virtual environment: `python -m venv .venv`
1. Activate the venv: `source ./bin/active`
1. Install the Prerequisites: `pip install -r ../requirements.txt`
1. Execute the Python visualizer: `python zmq_live.py`

#### Object Detection (WiP)

Object detection can be performed with any open source model. We provide a ctypes Python API to invoke a C++ based object detection pipeline. Currently we implement [PointPillars](https://doi.org/10.48550/arXiv.1812.05784), through a fork of the [CUDA-PointPillars](https://github.com/NVIDIA-AI-IOT/CUDA-PointPillars/tree/092affc36c72d7b8f7530685d4c0f538d987a94b) repo, provided through NVIDIA AI IOT. We modify the code to run real-time by exposing the C++ and CUDA implementation through a Python API. This allows it to seamlessly integrate with the visualizer by passing the address of the point cloud data. 

We are actively working to improve this and to extend this to other models, such as [CenterPoint](https://github.com/tianweiy/CenterPoint).
