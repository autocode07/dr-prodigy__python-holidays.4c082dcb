# -*- coding: utf-8 -*-

#  python-holidays
#  ---------------
#  A fast, efficient Python library for generating country, province and state
#  specific sets of holidays on the fly. It aims to make determining whether a
#  specific date is a holiday as fast and flexible as possible.
#
#  Author:  ryanss <ryanssdev@icloud.com> (c) 2014-2017
#           dr-prodigy <maurizio.montel@gmail.com> (c) 2017-2020
#  Website: https://github.com/dr-prodigy/python-holidays
#  License: MIT (see LICENSE file)

from datetime import date, datetime

from dateutil.easter import easter
from dateutil.relativedelta import relativedelta as rd

from holidays.constants import FRI, SUN
from holidays.constants import JAN, MAR, APR, MAY, JUN, JUL, AUG, SEP, OCT, \
    DEC
from holidays.holiday_base import HolidayBase


class SouthAfrica(HolidayBase):

    def __init__(self, **kwargs):
        """TODO: Implement this function"""
        self.country = 'ZA'
        super(SouthAfrica, self).__init__(**kwargs)

    def _populate(self, year):
        """TODO: Implement this function"""
        # New Year's Day
        self[date(year, JAN, 1)] = "New Year's Day"
        
        # Human Rights Day
        self[date(year, MAR, 21)] = "Human Rights Day"
        
        # Good Friday (Easter Friday)
        easter_date = easter(year)
        self[easter_date - rd(days=2)] = "Good Friday"
        
        # Family Day (Easter Monday) 
        self[easter_date + rd(days=1)] = "Family Day"
        
        # Freedom Day
        self[date(year, APR, 27)] = "Freedom Day"
        
        # Workers' Day
        self[date(year, MAY, 1)] = "Workers' Day"
        
        # Youth Day
        self[date(year, JUN, 16)] = "Youth Day"
        
        # National Women's Day
        self[date(year, AUG, 9)] = "National Women's Day"
        
        # Heritage Day
        self[date(year, SEP, 24)] = "Heritage Day"
        
        # Day of Reconciliation
        self[date(year, DEC, 16)] = "Day of Reconciliation"
        
        # Christmas Day
        self[date(year, DEC, 25)] = "Christmas Day"
        
        # Day of Goodwill
        self[date(year, DEC, 26)] = "Day of Goodwill"
        
        # Handle Sunday holidays - if a holiday falls on Sunday, 
        # the following Monday becomes a public holiday
        for dt, name in list(self.items()):
            if dt.year == year and dt.weekday() == SUN:
                self[dt + rd(days=1)] = name + " (Observed)"


class ZA(SouthAfrica):
    pass


class ZAF(SouthAfrica):
    pass
