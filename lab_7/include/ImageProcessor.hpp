#pragma once
#include <opencv2/opencv.hpp>

enum class ProcessMode { ORIGINAL, GRAY, CANNY, BLUR, INVERSE, EXIT, NONE };

class ImageProcessor {
public:
    void setMode(ProcessMode mode);
    void process(cv::Mat& frame, int brightness);
private:
    ProcessMode currentMode = ProcessMode::ORIGINAL;
};