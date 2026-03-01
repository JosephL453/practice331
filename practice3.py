from abc import ABC, abstractmethod

class CloudStorage(ABC):
    @abstractmethod
    def UploadFile(self, filename):
        pass

    @abstractmethod
    def DeleteFile(self, filename):
        pass

class LocalStorage(CloudStorage):
    def UploadFile(self, filename):
        print("Saving " + filename + " To Local Storage.")
    def DeleteFile(self, filename):
        print("Deleting " + filename + " From Local Storage.")

class AWSS3(CloudStorage):
    def UploadFile(self, filename):
        print("Connecting to AWS... Uploading " + filename + " to S3 Bucket.")
    def DeleteFile(self, filename):
        print("Sending API Request to AWS to Delete " + filename)

def SaveUserProfile(StorageTool, file):
    StorageTool.UploadFile(file)

s3 = AWSS3()
SaveUserProfile(s3, "image")