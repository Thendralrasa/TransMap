import json


def data_sample():
    data = {
    "COMBI switch is on" : "COMB_OUT_C4_V02=12V",
    "combi is on instantly" : "COMB_OUT_C2_V01=14.2V",
    "Vehicle charged" : "CHAR_IN_V1_V01=1",
    "vehicle battery 10%" : "CHAR_OUT_V2_V02=10",
    "Headlights turned on" : "LIGHT_OUT_V1_V01=ON",
    "Headlights turned off" : "LIGHT_OUT_V1_V02=OFF",
    "Engine started" : "ENG_IN_V2_V01=RUN",
    "Engine stopped" : "ENG_OUT_V2_V02=STOP",
    "AC switched on" : "AC_OUT_V3_V01=ON",
    "AC switched off" : "AC_OUT_V3_V02=OFF",
    "Door opened" : "DOOR_IN_V1_V01=OPEN",
    "Door closed" : "DOOR_OUT_V1_V02=CLOSED",
    "Brake applied" : "BRAKE_IN_V2_V01=ACTIVE",
    "Brake released" : "BRAKE_OUT_V2_V02=INACTIVE",
    "Horn pressed" : "HORN_OUT_V1_V01=ON",
    "Horn released" : "HORN_OUT_V1_V02=OFF",
    "Fuel level 50%" : "FUEL_OUT_V3_V01=50",
    "Fuel level low" : "FUEL_OUT_V3_V02=15",
    "Wipers on" : "WIPER_OUT_V1_V01=ON",
    "Wipers off" : "WIPER_OUT_V1_V02=OFF",
    "Battery full" : "CHAR_OUT_V2_V03=100",
    "Battery medium" : "CHAR_OUT_V2_V04=55",
    "Battery low" : "CHAR_OUT_V2_V05=20",
    "GPS active" : "GPS_OUT_V1_V01=ON",
    "GPS inactive" : "GPS_OUT_V1_V02=OFF",
    "Navigation system on" : "AUDIO_OUT_V2_V01=ON",
    "Navigation system off" : "AUDIO_OUT_V2_V02=OFF",
    "Window rolled up" : "WIN_OUT_V1_V01=UP",
    "Window rolled down" : "WIN_OUT_V1_V02=DOWN",
    "Seatbelt fastened" : "BELT_OUT_V1_V01=SECURE",
    "Seatbelt unfastened" : "BELT_OUT_V1_V02=UNSECURE"
    }

    with open(r"D:\TransMap\translator_data\translator_data\data\data.json","w") as writer:
        json.dump(data, writer, indent=4)
        print("created")


if __name__ == "__main__":
    data_sample()
