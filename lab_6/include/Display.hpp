#pragma once
#include <string>
#include <opencv2/opencv.hpp>

class Display {
public:
    Display(const std::string& name);
    void show(const cv::Mat& frame);
    int brightness = 50;
private:
    std::string windowName;
};