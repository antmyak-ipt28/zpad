#include <opencv2/opencv.hpp>
#include "KeyProcessor.hpp"

ProcessMode KeyProcessor::processKeys() {
  int key = cv::waitKey(30);
  if (key == 27) { // ESC
    return ProcessMode::EXIT;
  } 

  switch (key) {
      case '1': return ProcessMode::ORIGINAL;
      case '2': return ProcessMode::GRAY;
      case '3': return ProcessMode::CANNY;
      case '4': return ProcessMode::BLUR;
      case '5': return ProcessMode::INVERSE;
      default: return ProcessMode::NONE;
  }
}