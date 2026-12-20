# Scene timing. Pass nine durations in seconds to fit a voice recording.
import json,sys
S=sys.argv[1]; nat=[210,90,180,330,210,300,180,150,210]
dur=[round(float(x)*30) for x in sys.argv[2:]] or nat
st=[sum(dur[:i]) for i in range(len(dur))]
ev=[(0,12,'whoosh'),(0,24,'thud'),(0,49,'thud'),(0,56,'pop')]+[(0,a,'pop') for a in(92,108,120,130,138,145,151,157,162,167,171,174)]+[(0,178,'thud'),(1,0,'whoosh'),(1,14,'thud'),(1,72,'click'),
(2,4,'whoosh'),(2,34,'pop'),(2,59,'shutter'),(2,84,'whoosh'),(2,98,'pop'),(2,112,'thud'),(2,148,'click'),
(3,2,'thud'),(3,34,'click'),(3,36,'pop'),(3,54,'whoosh'),(3,58,'thud'),(3,74,'pop'),(3,82,'pop'),(3,88,'pop'),(3,112,'whoosh'),(3,116,'thud'),(3,126,'ding'),(3,186,'whoosh'),(3,220,'click'),(3,222,'ding'),(3,240,'click'),(3,242,'ding'),(3,260,'click'),(3,262,'ding'),
(4,0,'whoosh'),(4,27,'click'),(4,30,'pop'),(4,43,'pop'),(4,56,'pop'),(4,69,'pop'),(4,92,'whoosh'),(4,112,'pop'),(4,148,'click'),(4,162,'ding'),
(5,2,'whoosh'),(5,28,'click'),(5,40,'pop'),(5,104,'whoosh'),(5,114,'ding'),(5,180,'click'),(5,188,'pop'),(5,214,'coin'),
(6,6,'whoosh'),(6,44,'click'),(6,66,'thud'),(6,68,'coin'),(6,84,'whoosh'),(6,96,'whoosh'),
(7,0,'whoosh'),(7,10,'thud'),(7,56,'click'),(7,94,'click'),
(8,2,'whoosh'),(8,12,'thud'),(8,20,'pop'),(8,26,'pop'),(8,32,'pop'),(8,40,'thud'),(8,62,'ding')]
json.dump(dict(starts=st,natural=nat,durations=dur,end=sum(dur),events=ev),open(S+'/ad/src/tl.json','w')); print(st,sum(dur)/30)
