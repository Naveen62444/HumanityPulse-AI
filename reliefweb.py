"""Optional ReliefWeb reports. Set an approved RELIEFWEB_APPNAME."""
from feeds import get_json
URL='https://api.reliefweb.int/v2/reports'

def parse_reports(payload):
    result=[]
    for item in payload.get('data',[]):
        fields=item.get('fields') or {}
        date=fields.get('date') or {}
        result.append({'title':fields.get('title') or 'Untitled situation report',
                       'url':fields.get('url') or fields.get('url_alias') or '',
                       'date':date.get('created','') if isinstance(date,dict) else '',
                       'source':'ReliefWeb'})
    return result

def fetch_reports(appname):
    return parse_reports(get_json(URL,{'appname':appname,'limit':30,'profile':'list','sort[]':'date:desc'}))
