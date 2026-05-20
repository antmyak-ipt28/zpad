#include "Display.hpp"
#include <iostream>

Display::Display(const std::string& name) : windowName(name) {
    cv::namedWindow(windowName);
    cv::createTrackbar("Brightness", windowName, &brightness, 100);
}

void Display::show(const cv::Mat& frame) {
    cv::imshow(windowName, frame);
}