from django import template

register = template.Library()

@register.filter
def sortSectionByDayOfWeek(sections):
    for section in sections:
        section.day_of_week_num = section.dayOfWeek()
    return sections

@register.filter
def formatPhoneNumber(phoneNum):
    new_phone = phoneNum[0:3] + "-" + phoneNum[4:7] + "-" + phoneNum[7:10]
    return new_phone