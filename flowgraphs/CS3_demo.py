#!/usr/bin/env python3
# -*- coding: utf-8 -*-

#
# SPDX-License-Identifier: GPL-3.0
#
# GNU Radio Python Flow Graph
# Title: Not titled yet
# Author: wimnet
# GNU Radio version: v3.11.0.0git-559-gbfa461dc

from PyQt5 import Qt
from gnuradio import qtgui
from gnuradio import analog
from gnuradio import blocks
from gnuradio import gr
from gnuradio.filter import firdes
from gnuradio.fft import window
import sys
import signal
from PyQt5 import Qt
from argparse import ArgumentParser
from gnuradio.eng_arg import eng_float, intx
from gnuradio import eng_notation
from gnuradio import lidarModule
from gnuradio import network
from gnuradio import uhd
import time
from gnuradio.qtgui import Range, RangeWidget
from PyQt5 import QtCore
import sip



class CS3_demo(gr.top_block, Qt.QWidget):

    def __init__(self):
        gr.top_block.__init__(self, "Not titled yet", catch_exceptions=True)
        Qt.QWidget.__init__(self)
        self.setWindowTitle("Not titled yet")
        qtgui.util.check_set_qss()
        try:
            self.setWindowIcon(Qt.QIcon.fromTheme('gnuradio-grc'))
        except BaseException as exc:
            print(f"Qt GUI: Could not set Icon: {str(exc)}", file=sys.stderr)
        self.top_scroll_layout = Qt.QVBoxLayout()
        self.setLayout(self.top_scroll_layout)
        self.top_scroll = Qt.QScrollArea()
        self.top_scroll.setFrameStyle(Qt.QFrame.NoFrame)
        self.top_scroll_layout.addWidget(self.top_scroll)
        self.top_scroll.setWidgetResizable(True)
        self.top_widget = Qt.QWidget()
        self.top_scroll.setWidget(self.top_widget)
        self.top_layout = Qt.QVBoxLayout(self.top_widget)
        self.top_grid_layout = Qt.QGridLayout()
        self.top_layout.addLayout(self.top_grid_layout)

        self.settings = Qt.QSettings("GNU Radio", "CS3_demo")

        try:
            geometry = self.settings.value("geometry")
            if geometry:
                self.restoreGeometry(geometry)
        except BaseException as exc:
            print(f"Qt GUI: Could not restore geometry: {str(exc)}", file=sys.stderr)

        ##################################################
        # Variables
        ##################################################
        self.data_subcarriers = data_subcarriers = [-250, -249, -248, -247, -246, -245, -244, -243, -242, -240, -239, -238, -237, -236, -235, -234, -233, -232, -230, -229, -228, -227, -226, -225, -224, -223, -222, -220, -219, -218, -217, -216, -215, -214, -213, -212, -210, -209, -208, -207, -206, -205, -204, -203, -202, -200, -199, -198, -197, -196, -195, -194, -193, -192, -190, -189, -188, -187, -186, -185, -184, -183, -182, -180, -179, -178, -177, -176, -175, -174, -173, -172, -170, -169, -168, -167, -166, -165, -164, -163, -162, -160, -159, -158, -157, -156, -155, -154, -153, -152, -150, -149, -148, -147, -146, -145, -144, -143, -142, -140, -139, -138, -137, -136, -135, -134, -133, -132, -130, -129, -128, -127, -126, -125, -124, -123, -122, -120, -119, -118, -117, -116, -115, -114, -113, -112, -110, -109, -108, -107, -106, -105, -104, -103, -102, -100, -99, -98, -97, -96, -95, -94, -93, -92, -90, -89, -88, -87, -86, -85, -84, -83, -82, -80, -79, -78, -77, -76, -75, -74, -73, -72, -70, -69, -68, -67, -66, -65, -64, -63, -62, -60, -59, -58, -57, -56, -55, -54, -53, -52, -50, -49, -48, -47, -46, -45, -44, -43, -42, -40, -39, -38, -37, -36, -35, -34, -33, -32, -30, -29, -28, -27, -26, -25, -24, -23, -22, -20, -19, -18, -17, -16, -15, -14, -13, -12, -10, -9, -8, -7, -6, -5, -4, -3, -2, 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 17, 18, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 31, 32, 33, 34, 35, 36, 37, 38, 40, 41, 42, 43, 44, 45, 46, 47, 48, 50, 51, 52, 53, 54, 55, 56, 57, 58, 60, 61, 62, 63, 64, 65, 66, 67, 68, 70, 71, 72, 73, 74, 75, 76, 77, 78, 80, 81, 82, 83, 84, 85, 86, 87, 88, 90, 91, 92, 93, 94, 95, 96, 97, 98, 100, 101, 102, 103, 104, 105, 106, 107, 108, 110, 111, 112, 113, 114, 115, 116, 117, 118, 120, 121, 122, 123, 124, 125, 126, 127, 128, 130, 131, 132, 133, 134, 135, 136, 137, 138, 140, 141, 142, 143, 144, 145, 146, 147, 148, 150, 151, 152, 153, 154, 155, 156, 157, 158, 160, 161, 162, 163, 164, 165, 166, 167, 168, 170, 171, 172, 173, 174, 175, 176, 177, 178, 180, 181, 182, 183, 184, 185, 186, 187, 188, 190, 191, 192, 193, 194, 195, 196, 197, 198, 200, 201, 202, 203, 204, 205, 206, 207, 208, 210, 211, 212, 213, 214, 215, 216, 217, 218, 220, 221, 222, 223, 224, 225, 226, 227, 228, 230, 231, 232, 233, 234, 235, 236, 237, 238, 240, 241, 242, 243, 244, 245, 246, 247, 248, 250]
        self.usrp_gain_rx = usrp_gain_rx = 1
        self.usrp_gain = usrp_gain = 1
        self.usrp_addr = usrp_addr = "addr=192.168.10.3"
        self.threshold = threshold = 0.8
        self.subdev = subdev = "A:0"
        self.samp_rate = samp_rate = 20e6
        self.pilot_subcarriers = pilot_subcarriers = [-251, -241, -231, -221, -211, -201, -191, -181, -171, -161, -151, -141, -131, -121, -111, -101, -91, -81, -71, -61, -51, -41, -31, -21, -11, -1, 9, 19, 29, 39, 49, 59, 69, 79, 89, 99, 109, 119, 129, 139, 149, 159, 169, 179, 189, 199, 209, 219, 229, 239, 249]
        self.packet_len_tag = packet_len_tag = "packet_len"
        self.num_data_carriers = num_data_carriers = len(data_subcarriers)
        self.mult = mult = 2
        self.min_r = min_r = 3e-6
        self.min_p = min_p = 1e-6
        self.lidar_pkt_len = lidar_pkt_len = 1206

        ##################################################
        # Blocks
        ##################################################

        self._usrp_gain_rx_range = Range(0, 37.5, 0.5, 1, 200)
        self._usrp_gain_rx_win = RangeWidget(self._usrp_gain_rx_range, self.set_usrp_gain_rx, "'usrp_gain_rx'", "counter_slider", float, QtCore.Qt.Horizontal)
        self.top_layout.addWidget(self._usrp_gain_rx_win)
        self._usrp_gain_range = Range(0, 37.5, 0.5, 1, 200)
        self._usrp_gain_win = RangeWidget(self._usrp_gain_range, self.set_usrp_gain, "'usrp_gain'", "counter_slider", float, QtCore.Qt.Horizontal)
        self.top_layout.addWidget(self._usrp_gain_win)
        self._threshold_range = Range(0, 1, 0.01, 0.8, 200)
        self._threshold_win = RangeWidget(self._threshold_range, self.set_threshold, "'threshold'", "counter_slider", float, QtCore.Qt.Horizontal)
        self.top_layout.addWidget(self._threshold_win)
        self._mult_range = Range(0, 10, 0.01, 2, 200)
        self._mult_win = RangeWidget(self._mult_range, self.set_mult, "'mult'", "counter_slider", float, QtCore.Qt.Horizontal)
        self.top_layout.addWidget(self._mult_win)
        self._min_r_range = Range(0, 1, 1e-6, 3e-6, 200)
        self._min_r_win = RangeWidget(self._min_r_range, self.set_min_r, "'min_r'", "counter_slider", float, QtCore.Qt.Horizontal)
        self.top_layout.addWidget(self._min_r_win)
        self._min_p_range = Range(0, 1, 1e-6, 1e-6, 200)
        self._min_p_win = RangeWidget(self._min_p_range, self.set_min_p, "'min_p'", "counter_slider", float, QtCore.Qt.Horizontal)
        self.top_layout.addWidget(self._min_p_win)
        self.uhd_usrp_source_0_0_0 = uhd.usrp_source(
            ",".join((usrp_addr, '')),
            uhd.stream_args(
                cpu_format="fc32",
                args='',
                channels=list(range(0,1)),
            ),
        )
        self.uhd_usrp_source_0_0_0.set_subdev_spec("B:0", 0)
        self.uhd_usrp_source_0_0_0.set_samp_rate(samp_rate)
        self.uhd_usrp_source_0_0_0.set_time_unknown_pps(uhd.time_spec(0))

        self.uhd_usrp_source_0_0_0.set_center_freq(3e9, 0)
        self.uhd_usrp_source_0_0_0.set_antenna('RX2', 0)
        self.uhd_usrp_source_0_0_0.set_gain(usrp_gain_rx, 0)
        self.uhd_usrp_sink_0_0 = uhd.usrp_sink(
            ",".join((usrp_addr, "ignore-cal-file=1")),
            uhd.stream_args(
                cpu_format="fc32",
                args='',
                channels=list(range(0,1)),
            ),
            '',
        )
        self.uhd_usrp_sink_0_0.set_subdev_spec(subdev, 0)
        self.uhd_usrp_sink_0_0.set_samp_rate(samp_rate)
        self.uhd_usrp_sink_0_0.set_time_unknown_pps(uhd.time_spec(0))

        self.uhd_usrp_sink_0_0.set_center_freq(3e9, 0)
        self.uhd_usrp_sink_0_0.set_antenna('TX/RX', 0)
        self.uhd_usrp_sink_0_0.set_gain(usrp_gain, 0)
        self.qtgui_time_sink_x_1_0 = qtgui.time_sink_f(
            (7488*8), #size
            samp_rate, #samp_rate
            "SC Metric", #name
            2, #number of inputs
            None # parent
        )
        self.qtgui_time_sink_x_1_0.set_update_time(0.10)
        self.qtgui_time_sink_x_1_0.set_y_axis(-1, 1)

        self.qtgui_time_sink_x_1_0.set_y_label('Amplitude', "Magnitude")

        self.qtgui_time_sink_x_1_0.enable_tags(True)
        self.qtgui_time_sink_x_1_0.set_trigger_mode(qtgui.TRIG_MODE_AUTO, qtgui.TRIG_SLOPE_POS, 0.0, 0, 0, '')
        self.qtgui_time_sink_x_1_0.enable_autoscale(False)
        self.qtgui_time_sink_x_1_0.enable_grid(False)
        self.qtgui_time_sink_x_1_0.enable_axis_labels(True)
        self.qtgui_time_sink_x_1_0.enable_control_panel(True)
        self.qtgui_time_sink_x_1_0.enable_stem_plot(False)


        labels = ['M', 'M Smoothed', 'Signal 3', 'Signal 4', 'Signal 5',
            'Signal 6', 'Signal 7', 'Signal 8', 'Signal 9', 'Signal 10']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ['blue', 'green', 'green', 'black', 'cyan',
            'magenta', 'yellow', 'dark red', 'dark green', 'dark blue']
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]
        styles = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        markers = [-1, -1, -1, -1, -1,
            -1, -1, -1, -1, -1]


        for i in range(2):
            if len(labels[i]) == 0:
                self.qtgui_time_sink_x_1_0.set_line_label(i, "Data {0}".format(i))
            else:
                self.qtgui_time_sink_x_1_0.set_line_label(i, labels[i])
            self.qtgui_time_sink_x_1_0.set_line_width(i, widths[i])
            self.qtgui_time_sink_x_1_0.set_line_color(i, colors[i])
            self.qtgui_time_sink_x_1_0.set_line_style(i, styles[i])
            self.qtgui_time_sink_x_1_0.set_line_marker(i, markers[i])
            self.qtgui_time_sink_x_1_0.set_line_alpha(i, alphas[i])

        self._qtgui_time_sink_x_1_0_win = sip.wrapinstance(self.qtgui_time_sink_x_1_0.qwidget(), Qt.QWidget)
        self.top_layout.addWidget(self._qtgui_time_sink_x_1_0_win)
        self.qtgui_freq_sink_x_0 = qtgui.freq_sink_c(
            1024, #size
            window.WIN_BLACKMAN_hARRIS, #wintype
            0, #fc
            samp_rate, #bw
            "", #name
            1,
            None # parent
        )
        self.qtgui_freq_sink_x_0.set_update_time(0.10)
        self.qtgui_freq_sink_x_0.set_y_axis((-140), 10)
        self.qtgui_freq_sink_x_0.set_y_label('Relative Gain', 'dB')
        self.qtgui_freq_sink_x_0.set_trigger_mode(qtgui.TRIG_MODE_FREE, 0.0, 0, "")
        self.qtgui_freq_sink_x_0.enable_autoscale(False)
        self.qtgui_freq_sink_x_0.enable_grid(False)
        self.qtgui_freq_sink_x_0.set_fft_average(1.0)
        self.qtgui_freq_sink_x_0.enable_axis_labels(True)
        self.qtgui_freq_sink_x_0.enable_control_panel(True)
        self.qtgui_freq_sink_x_0.set_fft_window_normalized(False)



        labels = ['', '', '', '', '',
            '', '', '', '', '']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ["blue", "red", "green", "black", "cyan",
            "magenta", "yellow", "dark red", "dark green", "dark blue"]
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]

        for i in range(1):
            if len(labels[i]) == 0:
                self.qtgui_freq_sink_x_0.set_line_label(i, "Data {0}".format(i))
            else:
                self.qtgui_freq_sink_x_0.set_line_label(i, labels[i])
            self.qtgui_freq_sink_x_0.set_line_width(i, widths[i])
            self.qtgui_freq_sink_x_0.set_line_color(i, colors[i])
            self.qtgui_freq_sink_x_0.set_line_alpha(i, alphas[i])

        self._qtgui_freq_sink_x_0_win = sip.wrapinstance(self.qtgui_freq_sink_x_0.qwidget(), Qt.QWidget)
        self.top_layout.addWidget(self._qtgui_freq_sink_x_0_win)
        self.qtgui_const_sink_x_1 = qtgui.const_sink_c(
            1024, #size
            "RX Constellation", #name
            1, #number of inputs
            None # parent
        )
        self.qtgui_const_sink_x_1.set_update_time(0.10)
        self.qtgui_const_sink_x_1.set_y_axis((-2), 2)
        self.qtgui_const_sink_x_1.set_x_axis((-2), 2)
        self.qtgui_const_sink_x_1.set_trigger_mode(qtgui.TRIG_MODE_FREE, qtgui.TRIG_SLOPE_POS, 0.0, 0, "")
        self.qtgui_const_sink_x_1.enable_autoscale(False)
        self.qtgui_const_sink_x_1.enable_grid(True)
        self.qtgui_const_sink_x_1.enable_axis_labels(True)


        labels = ['', '', '', '', '',
            '', '', '', '', '']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ["blue", "red", "green", "black", "cyan",
            "magenta", "yellow", "dark red", "dark green", "dark blue"]
        styles = [0, 0, 0, 0, 0,
            0, 0, 0, 0, 0]
        markers = [0, 0, 0, 0, 0,
            0, 0, 0, 0, 0]
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]

        for i in range(1):
            if len(labels[i]) == 0:
                self.qtgui_const_sink_x_1.set_line_label(i, "Data {0}".format(i))
            else:
                self.qtgui_const_sink_x_1.set_line_label(i, labels[i])
            self.qtgui_const_sink_x_1.set_line_width(i, widths[i])
            self.qtgui_const_sink_x_1.set_line_color(i, colors[i])
            self.qtgui_const_sink_x_1.set_line_style(i, styles[i])
            self.qtgui_const_sink_x_1.set_line_marker(i, markers[i])
            self.qtgui_const_sink_x_1.set_line_alpha(i, alphas[i])

        self._qtgui_const_sink_x_1_win = sip.wrapinstance(self.qtgui_const_sink_x_1.qwidget(), Qt.QWidget)
        self.top_layout.addWidget(self._qtgui_const_sink_x_1_win)
        self.network_udp_source_0 = network.udp_source(gr.sizeof_char, 1, 2368, 0, lidar_pkt_len, True, False, False)
        self.lidarModule_OFDM_Packetizer_0 = lidarModule.OFDM_Packetizer(4, 512, 64, data_subcarriers, pilot_subcarriers, 10, False, packet_len_tag)
        self.lidarModule_OFDM_Packetizer_0.set_min_output_buffer((2**15))
        self.lidarModule_OFDM_Detector_0 = lidarModule.OFDM_Detector(7488, 512, 64, 20e6, threshold, min_r, min_p)
        self.lidarModule_OFDM_Demod_0_0 = lidarModule.OFDM_Demod(20e6, 4, 512, 64, data_subcarriers, pilot_subcarriers, 10, True, packet_len_tag, 1206, 11)
        self.lidarModule_OFDM_Demod_0_0.set_min_output_buffer((2**15))
        self.blocks_stream_to_tagged_stream_0_0 = blocks.stream_to_tagged_stream(gr.sizeof_char, 1, lidar_pkt_len, packet_len_tag)
        self.blocks_stream_to_tagged_stream_0 = blocks.stream_to_tagged_stream(gr.sizeof_char, 1, lidar_pkt_len, packet_len_tag)
        self.blocks_stream_mux_0 = blocks.stream_mux(gr.sizeof_gr_complex*1, (500,7488,500))
        self.blocks_null_sink_0_1 = blocks.null_sink(gr.sizeof_char*1)
        self.blocks_null_sink_0 = blocks.null_sink(gr.sizeof_gr_complex*1)
        self.blocks_multiply_const_xx_0 = blocks.multiply_const_cc(mult, 1)
        self.analog_const_source_x_0 = analog.sig_source_c(0, analog.GR_CONST_WAVE, 0, 0, 0)


        ##################################################
        # Connections
        ##################################################
        self.connect((self.analog_const_source_x_0, 0), (self.blocks_stream_mux_0, 0))
        self.connect((self.analog_const_source_x_0, 0), (self.blocks_stream_mux_0, 2))
        self.connect((self.blocks_multiply_const_xx_0, 0), (self.qtgui_freq_sink_x_0, 0))
        self.connect((self.blocks_multiply_const_xx_0, 0), (self.uhd_usrp_sink_0_0, 0))
        self.connect((self.blocks_stream_mux_0, 0), (self.blocks_multiply_const_xx_0, 0))
        self.connect((self.blocks_stream_to_tagged_stream_0, 0), (self.lidarModule_OFDM_Packetizer_0, 0))
        self.connect((self.blocks_stream_to_tagged_stream_0_0, 0), (self.blocks_null_sink_0_1, 0))
        self.connect((self.lidarModule_OFDM_Demod_0_0, 0), (self.blocks_stream_to_tagged_stream_0_0, 0))
        self.connect((self.lidarModule_OFDM_Demod_0_0, 1), (self.qtgui_const_sink_x_1, 0))
        self.connect((self.lidarModule_OFDM_Detector_0, 2), (self.blocks_null_sink_0, 0))
        self.connect((self.lidarModule_OFDM_Detector_0, 3), (self.lidarModule_OFDM_Demod_0_0, 0))
        self.connect((self.lidarModule_OFDM_Detector_0, 0), (self.qtgui_time_sink_x_1_0, 0))
        self.connect((self.lidarModule_OFDM_Detector_0, 1), (self.qtgui_time_sink_x_1_0, 1))
        self.connect((self.lidarModule_OFDM_Packetizer_0, 0), (self.blocks_stream_mux_0, 1))
        self.connect((self.network_udp_source_0, 0), (self.blocks_stream_to_tagged_stream_0, 0))
        self.connect((self.uhd_usrp_source_0_0_0, 0), (self.lidarModule_OFDM_Detector_0, 0))


    def closeEvent(self, event):
        self.settings = Qt.QSettings("GNU Radio", "CS3_demo")
        self.settings.setValue("geometry", self.saveGeometry())
        self.stop()
        self.wait()

        event.accept()

    def get_data_subcarriers(self):
        return self.data_subcarriers

    def set_data_subcarriers(self, data_subcarriers):
        self.data_subcarriers = data_subcarriers
        self.set_num_data_carriers(len(self.data_subcarriers))

    def get_usrp_gain_rx(self):
        return self.usrp_gain_rx

    def set_usrp_gain_rx(self, usrp_gain_rx):
        self.usrp_gain_rx = usrp_gain_rx
        self.uhd_usrp_source_0_0_0.set_gain(self.usrp_gain_rx, 0)

    def get_usrp_gain(self):
        return self.usrp_gain

    def set_usrp_gain(self, usrp_gain):
        self.usrp_gain = usrp_gain
        self.uhd_usrp_sink_0_0.set_gain(self.usrp_gain, 0)

    def get_usrp_addr(self):
        return self.usrp_addr

    def set_usrp_addr(self, usrp_addr):
        self.usrp_addr = usrp_addr

    def get_threshold(self):
        return self.threshold

    def set_threshold(self, threshold):
        self.threshold = threshold

    def get_subdev(self):
        return self.subdev

    def set_subdev(self, subdev):
        self.subdev = subdev

    def get_samp_rate(self):
        return self.samp_rate

    def set_samp_rate(self, samp_rate):
        self.samp_rate = samp_rate
        self.qtgui_freq_sink_x_0.set_frequency_range(0, self.samp_rate)
        self.qtgui_time_sink_x_1_0.set_samp_rate(self.samp_rate)
        self.uhd_usrp_sink_0_0.set_samp_rate(self.samp_rate)
        self.uhd_usrp_source_0_0_0.set_samp_rate(self.samp_rate)

    def get_pilot_subcarriers(self):
        return self.pilot_subcarriers

    def set_pilot_subcarriers(self, pilot_subcarriers):
        self.pilot_subcarriers = pilot_subcarriers

    def get_packet_len_tag(self):
        return self.packet_len_tag

    def set_packet_len_tag(self, packet_len_tag):
        self.packet_len_tag = packet_len_tag

    def get_num_data_carriers(self):
        return self.num_data_carriers

    def set_num_data_carriers(self, num_data_carriers):
        self.num_data_carriers = num_data_carriers

    def get_mult(self):
        return self.mult

    def set_mult(self, mult):
        self.mult = mult
        self.blocks_multiply_const_xx_0.set_k(self.mult)

    def get_min_r(self):
        return self.min_r

    def set_min_r(self, min_r):
        self.min_r = min_r

    def get_min_p(self):
        return self.min_p

    def set_min_p(self, min_p):
        self.min_p = min_p

    def get_lidar_pkt_len(self):
        return self.lidar_pkt_len

    def set_lidar_pkt_len(self, lidar_pkt_len):
        self.lidar_pkt_len = lidar_pkt_len
        self.blocks_stream_to_tagged_stream_0.set_packet_len(self.lidar_pkt_len)
        self.blocks_stream_to_tagged_stream_0.set_packet_len_pmt(self.lidar_pkt_len)
        self.blocks_stream_to_tagged_stream_0_0.set_packet_len(self.lidar_pkt_len)
        self.blocks_stream_to_tagged_stream_0_0.set_packet_len_pmt(self.lidar_pkt_len)




def main(top_block_cls=CS3_demo, options=None):

    qapp = Qt.QApplication(sys.argv)

    tb = top_block_cls()

    tb.start()

    tb.show()

    def sig_handler(sig=None, frame=None):
        tb.stop()
        tb.wait()

        Qt.QApplication.quit()

    signal.signal(signal.SIGINT, sig_handler)
    signal.signal(signal.SIGTERM, sig_handler)

    timer = Qt.QTimer()
    timer.start(500)
    timer.timeout.connect(lambda: None)

    qapp.exec_()

if __name__ == '__main__':
    main()
