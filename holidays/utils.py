import inspect
import holidays
from datetime import date


def list_supported_countries():
    """List all supported countries incl. their abbreviation."""
    return [name for name, obj in
            inspect.getmembers(holidays.countries, inspect.isclass)]


def CountryHoliday(country, years=[], prov=None, state=None, expand=True,
                   observed=True):
    try:
        country_classes = inspect.getmembers(holidays.countries,
                                             inspect.isclass)
        country = next(obj for name, obj in country_classes if name == country)
        country_holiday = country(years=years, prov=prov, state=state,
                                  expand=expand, observed=observed)
    except StopIteration:
        raise KeyError("Country %s not available" % country)
    return country_holiday


def get_gre_date(year, Hmonth, Hday):
    """
    returns the gregian date of of a  of the given gregorian calendar
    yyyy year with Hijari Month & Day
    works *only* if hijri-converter library is installed, otherwise a warning
    is raised that this holiday is missing. hijri-converter requires
    Python >= 3.6
    """
    try:
        import hijri_converter
        # Convert Hijri date to Gregorian
        # Assuming we want to find the Hijri date closest to the given Gregorian year
        # We'll try the current Hijri year and adjacent years
        for hijri_year_offset in range(-2, 3):
            try:
                # Estimate Hijri year based on Gregorian year
                estimated_hijri_year = int((year - 622) * 1.030684) + hijri_year_offset
                hijri_date = hijri_converter.Hijri(estimated_hijri_year, Hmonth, Hday)
                gregorian_date = hijri_date.to_gregorian()
                
                # Check if the converted date falls within the desired Gregorian year
                if gregorian_date.year == year:
                    return gregorian_date
            except ValueError:
                # Invalid Hijri date, try next offset
                continue
        
        # If no exact match found, return the closest one
        estimated_hijri_year = int((year - 622) * 1.030684)
        try:
            hijri_date = hijri_converter.Hijri(estimated_hijri_year, Hmonth, Hday)
            return hijri_date.to_gregorian()
        except ValueError:
            # Try adjacent dates if the exact date is invalid
            for day_offset in range(1, 4):
                try:
                    hijri_date = hijri_converter.Hijri(estimated_hijri_year, Hmonth, Hday - day_offset)
                    return hijri_date.to_gregorian()
                except ValueError:
                    continue
            return None
            
    except ImportError:
        import warnings
        warnings.warn("hijri-converter library is required for Hijri date conversion but is not installed")
        return None
