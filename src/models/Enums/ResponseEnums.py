from enum import Enum

class ResponseSignal(Enum):
    """
    Enum class to represent different types of responses.
    """
    FILE_VALIDATED_SUCCESS = "File Validate Successfully"
    FILE_TYPE_NOT_SUPPORTED = "File Type Not Supported !"
    FILE_SIZE_EXCEEDED = "File Size Exceeded limits !"
    FILE_UPLOAD_SUCCESS = "File Upload Success"
    FILE_UPLOAD_FAILED = "File Upload Failed"
    PROCESSING_SUCCESS = "File Processing Success"
    PROCESSING_FAILED = "File Processing Failed"