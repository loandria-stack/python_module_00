#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_water_reminder.py                                 :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: loandria <loandria@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/30 12:05:40 by loandria            #+#    #+#            #
#   Updated: 2026/05/18 13:06:40 by loandria           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def ft_water_reminder():
    Day = int(input("Days since last watering: "))
    if Day > 2:
        print("Water the plants!")
    else:
        print("Plants are fine")
