#include "ImageProcessor.hpp"

void ImageProcessor::setMode(ProcessMode mode) {
    currentMode = mode;
}

void ImageProcessor::process(cv::Mat& frame, int brightness) {
    if (frame.empty()) return;
    frame.convertTo(frame, -1, 1, brightness);

    switch (currentMode) {
        case ProcessMode::GRAY: {
            cv::Mat gray;
            cv::cvtColor(frame, gray, cv::COLOR_BGR2GRAY);
            cv::cvtColor(gray, frame, cv::COLOR_GRAY2BGR); 
            break;
        }
        case ProcessMode::CANNY: {
            cv::Mat gray, edges;
            cv::cvtColor(frame, gray, cv::COLOR_BGR2GRAY);
            cv::Canny(gray, edges, 70, 120);
            cv::cvtColor(edges, frame, cv::COLOR_GRAY2BGR);
            break;
        }
        case ProcessMode::BLUR: {
            cv::GaussianBlur(frame, frame, cv::Size(15, 15), 0);
            break;
        }
        case ProcessMode::INVERSE: {
            cv::bitwise_not(frame, frame);
        }
        default:
            break; 
    }
}