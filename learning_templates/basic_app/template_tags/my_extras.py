from django import template
register = template.Library()

@register.filter(name='cut')
def cut(value, arg): 
    """This cut out all values of the args from the string!"""
    return value.replace(arg,'Heyy')

