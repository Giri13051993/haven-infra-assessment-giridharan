Varsha@LAPTOP-FTRANTLF MINGW64 ~/Documents/repo/haven-infra-assessment-giridharan (feature/photo-api-serive-up)
$ kubectl describe pod photo-api-55fcf8c694-vqpg4 -n haven
Name:             photo-api-55fcf8c694-vqpg4
Namespace:        haven
Priority:         0
Service Account:  photo-api
Node:             haven-control-plane/172.18.0.2
Start Time:       Sat, 12 Dec 2026 21:23:39 +0530
Labels:           app=photo-api
                  pod-template-hash=55fcf8c694
Annotations:      <none>
Status:           Running
IP:               10.244.0.7
IPs:
  IP:           10.244.0.7
Controlled By:  ReplicaSet/photo-api-55fcf8c694
Containers:
  photo-api:
    Container ID:   containerd://b13c43ff05dc951eac580b763d83068cf781b6c76f2d6fb7ddd10d266ee5faad
    Image:          haven/photo-api:dev
    Image ID:       docker.io/library/import-2026-12-12@sha256:e416e0058297d4f1b5bbd9fbb29621dd7d1768f2e6b6c6f8c05cd010d8587821
    Port:           8080/TCP
    Host Port:      0/TCP
    State:          Running
      Started:      Sat, 12 Dec 2026 21:23:40 +0530
    Ready:          True
    Restart Count:  0
    Liveness:       http-get http://:8080/healthz delay=5s timeout=1s period=5s #success=1 #failure=3
    Readiness:      http-get http://:8080/ready delay=0s timeout=1s period=5s #success=1 #failure=3
    Environment:    <none>
    Mounts:
      /var/run/secrets/kubernetes.io/serviceaccount from kube-api-access-xh7k9 (ro)
Conditions:
  Type                        Status
  PodReadyToStartContainers   True
  Initialized                 True
  Ready                       True
  ContainersReady             True
  PodScheduled                True
Volumes:
  kube-api-access-xh7k9:
    Type:                    Projected (a volume that contains injected data from multiple sources)
    TokenExpirationSeconds:  3607
    ConfigMapName:           kube-root-ca.crt
    Optional:                false
    DownwardAPI:             true
QoS Class:                   BestEffort
Node-Selectors:              <none>
Tolerations:                 node.kubernetes.io/not-ready:NoExecute op=Exists for 300s
                             node.kubernetes.io/unreachable:NoExecute op=Exists for 300s
Events:
  Type    Reason     Age    From               Message
  ----    ------     ----   ----               -------
  Normal  Scheduled  7m50s  default-scheduler  Successfully assigned haven/photo-api-55fcf8c694-vqpg4 to haven-control-plane
  Normal  Pulled     7m49s  kubelet            spec.containers{photo-api}: Container image "haven/photo-api:dev" already present on machine and can be accessed by the pod
  Normal  Created    7m49s  kubelet            spec.containers{photo-api}: Container created
  Normal  Started    7m49s  kubelet            spec.containers{photo-api}: Container started

Varsha@LAPTOP-FTRANTLF MINGW64 ~/Documents/repo/haven-infra-assessment-giridharan (feature/photo-api-serive-up)

