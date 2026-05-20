#include <iostream>
#include "CameraManager.hpp"
#include "ImageProcessor.hpp"
#include "Display.hpp"
#include "KeyProcessor.hpp"

int main() {
    CameraManager camera(0);
    if (!camera.isOpened()) {
        std::cerr << "Error: Camera is not available!" << std::endl;
        return -1;
    }

    ImageProcessor processor;
    KeyProcessor key_processor;
    Display window("lab6");
    cv::Mat frame;

    std::cout << "Controls: 1 - Original, 2 - Gray, 3 - Canny, 4 - Blur, 5 - Invert colors, ESC - Exit" << std::endl;

    while (true) {
        if (!camera.getFrame(frame)) break;

        processor.process(frame, window.brightness);
        window.show(frame);

        ProcessMode mode = key_processor.processKeys();
        if (mode == ProcessMode::EXIT) break;
        if (mode != ProcessMode::NONE) processor.setMode(mode);
    }

    return 0;
}