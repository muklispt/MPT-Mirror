
import shutil
import subprocess


class DeviceManager:
    """
    Handles Android device detection through Android Debug Bridge.
    """

    def __init__(self, adb_path=None):

        self.adb_path = adb_path or shutil.which("adb")

        if not self.adb_path:
            raise RuntimeError(
                "ADB not found. Please install Android Platform Tools "
                "and configure the system PATH."
            )

    def get_devices(self):
        """
        Retrieve connected Android devices.

        Returns:
            list: Connected device information.
        """

        try:
            result = subprocess.run(
                [self.adb_path, "devices", "-l"],
                capture_output=True,
                text=True,
                timeout=10,
                check=True
            )

            devices = []

            for line in result.stdout.splitlines()[1:]:

                line = line.strip()

                if not line:
                    continue

                parts = line.split()

                if len(parts) < 2:
                    continue

                serial = parts[0]
                status = parts[1]

                device_info = {
                    "serial": serial,
                    "status": status,
                    "model": None,
                    "product": None,
                    "device": None
                }

                # Extract additional device information
                for item in parts[2:]:

                    if ":" not in item:
                        continue

                    key, value = item.split(":", 1)

                    if key == "model":
                        device_info["model"] = value.replace("_", " ")

                    elif key == "product":
                        device_info["product"] = value

                    elif key == "device":
                        device_info["device"] = value

                devices.append(device_info)

            return devices

        except subprocess.TimeoutExpired:
            raise RuntimeError("ADB command timed out.")

        except subprocess.CalledProcessError as error:
            raise RuntimeError(
                f"ADB command failed: {error.stderr.strip()}"
            ) from error
