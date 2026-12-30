import os
import stat


weather_forecast_intervals = {
    
        "1d":  
                    [
                        "/home/time_traveller/macros/scripts/scripts_stage_six/scripts_stage_five/scripts_stage_four/scripts_stage_three/" \
                            "scripts_stage_two/scripts_stage_one/get_weather_forecast_1d_with_t.sh",
                    ],
        
        "2d":    
                    [   
                        "/home/time_traveller/macros/scripts/scripts_stage_six/scripts_stage_five/scripts_stage_four/scripts_stage_three/" \
                            "scripts_stage_two/scripts_stage_one/get_weather_forecast_2d_with_t.sh",
                    ],

        "3d":
                    [   
                        "/home/time_traveller/macros/scripts/scripts_stage_six/scripts_stage_five/scripts_stage_four/scripts_stage_three/" \
                            "scripts_stage_two/scripts_stage_one/get_weather_forecast_3d_with_t.sh",
                    ],

        "4d":
                    [   
                        "/home/time_traveller/macros/scripts/scripts_stage_six/scripts_stage_five/scripts_stage_four/scripts_stage_three/" \
                            "scripts_stage_two/scripts_stage_one/get_weather_forecast_4d_with_t.sh",
                    ],

}

weather_forecast_status_intervals = {
    
        "1d":  
                    [
                        "/home/time_traveller/macros/scripts/scripts_stage_six/scripts_stage_five/scripts_stage_four/scripts_stage_three/" \
                            "scripts_stage_two/scripts_stage_one/check_weather_forecast_1d_with_t_status.sh",
                    ],
        
        "2d":    
                    [   
                        "/home/time_traveller/macros/scripts/scripts_stage_six/scripts_stage_five/scripts_stage_four/scripts_stage_three/" \
                            "scripts_stage_two/scripts_stage_one/check_weather_forecast_2d_with_t_status.sh",
                    ],

        "3d":
                    [   
                        "/home/time_traveller/macros/scripts/scripts_stage_six/scripts_stage_five/scripts_stage_four/scripts_stage_three/" \
                            "scripts_stage_two/scripts_stage_one/check_weather_forecast_3d_with_t_status.sh",
                    ],

        "4d":
                    [   
                        "/home/time_traveller/macros/scripts/scripts_stage_six/scripts_stage_five/scripts_stage_four/scripts_stage_three/" \
                            "scripts_stage_two/scripts_stage_one/check_weather_forecast_4d_with_t_status.sh",
                    ],

}


def get_first_element(array):
    array = array

    first_element = array[0]
    array.remove(first_element)

    return first_element


print("1d | 2d | 3d | 4d")
interval = input("Choose interval among those options \n")


file_lines = []
file1 = "/home/time_traveller/macros/scripts/get_weather_forecast_simple.sh"

with open(file=file1, mode="rt", encoding="utf-8") as f:
    file_lines = f.readlines()


text_array = []
file_line = ""

for i in range(len(file_lines)):
    file_line = file_lines[i]
    
    if i >= 2:
        text_array.append(file_line)

text_to_replace = text_array
text_to_replace_length = len(text_to_replace)

replacing_text = weather_forecast_intervals[interval]
replacing_text_length = len(replacing_text)

new_text_array = text_array.copy()
new_text_array = replacing_text


file_lines2 = ["1" for i in range(2 + replacing_text_length + 1)]
file_lines2_length = len(file_lines2)
file2 = "/home/time_traveller/macros/scripts/get_weather_forecast_simple_v2.sh"

with open(file=file2, mode="wt", encoding="utf-8") as f:
    
    for i in range(file_lines2_length):
        if i < 2:
            file_line = file_lines[i]
            file_lines2[i] = file_line

        if i >= 2 and i < (2 + replacing_text_length):
            file_line2 = get_first_element(new_text_array)
            file_line2 += "\n"
            file_lines2[i] = file_line2

        if i >= (2 + replacing_text_length):
            file_lines2[i] = "\n"

    f.writelines(file_lines2)


file1 = file1
file2 = file2

os.chmod(file2, 33277)
file2_new = file1
os.remove(file1)
os.rename(file2, file2_new)


file_lines = []
file1 = "/home/time_traveller/macros/scripts/check_weather_forecast_simple_status.sh"

with open(file=file1, mode="rt", encoding="utf-8") as f:
    file_lines = f.readlines()


text_array = []
file_line = ""

for i in range(len(file_lines)):
    file_line = file_lines[i]
    
    if i >= 2:
        text_array.append(file_line)

text_to_replace = text_array
text_to_replace_length = len(text_to_replace)

replacing_text = weather_forecast_status_intervals[interval]
replacing_text_length = len(replacing_text)

new_text_array = text_array.copy()
new_text_array = replacing_text


file_lines2 = ["1" for i in range(2 + replacing_text_length + 1)]
file_lines2_length = len(file_lines2)
file2 = "/home/time_traveller/macros/scripts/check_weather_forecast_simple_status_v2.sh"

with open(file=file2, mode="wt", encoding="utf-8") as f:
    
    for i in range(file_lines2_length):
        if i < 2:
            file_line = file_lines[i]
            file_lines2[i] = file_line

        if i >= 2 and i < (2 + replacing_text_length):
            file_line2 = get_first_element(new_text_array)
            file_line2 += "\n"
            file_lines2[i] = file_line2

        if i >= (2 + replacing_text_length):
            file_lines2[i] = "\n"

    f.writelines(file_lines2)


file1 = file1
file2 = file2

os.chmod(file2, 33277)
file2_new = file1
os.remove(file1)
os.rename(file2, file2_new)

