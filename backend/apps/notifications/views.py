from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import TravelNotice, NoticeTemplate
from .serializers import TravelNoticeSerializer, NoticeTemplateSerializer


class TravelNoticeViewSet(viewsets.ModelViewSet):
    serializer_class = TravelNoticeSerializer

    def get_queryset(self):
        queryset = TravelNotice.objects.select_related("route").all()
        route_id = self.request.query_params.get("route")
        notice_type = self.request.query_params.get("notice_type")
        if route_id:
            queryset = queryset.filter(route_id=route_id)
        if notice_type:
            queryset = queryset.filter(notice_type=notice_type)
        return queryset

    @action(detail=False, methods=["get"])
    def templates(self, request):
        templates = NoticeTemplate.objects.all()
        serializer = NoticeTemplateSerializer(templates, many=True)
        return Response(serializer.data)


class NoticeTemplateViewSet(viewsets.ModelViewSet):
    serializer_class = NoticeTemplateSerializer

    def get_queryset(self):
        queryset = NoticeTemplate.objects.all()
        notice_type = self.request.query_params.get("notice_type")
        if notice_type:
            queryset = queryset.filter(notice_type=notice_type)
        return queryset

    def perform_destroy(self, instance):
        if instance.is_system:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied("系统内置模板不可删除")
        instance.delete()
