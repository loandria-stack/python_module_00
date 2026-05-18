#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_plot_area.py                                      :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: loandria <loandria@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/30 12:05:35 by loandria            #+#    #+#            #
#   Updated: 2026/05/18 12:58:11 by loandria           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def ft_plot_area():
    length = input("Enter length: ")
    width = input("Enter width: ")
    total = int(length) * int(width)
    print(f"Plot area:{total}")
