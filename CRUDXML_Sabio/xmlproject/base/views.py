from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Message
import xml.etree.ElementTree as ET


# Helper: Convert one message to XML
def message_to_xml(message):
    root = ET.Element("message")
    ET.SubElement(root, "id").text = str(message.id)
    ET.SubElement(root, "name").text = message.name
    ET.SubElement(root, "email").text = message.email
    ET.SubElement(root, "content").text = message.content
    return ET.tostring(root)


# Helper: Convert queryset to XML
def messages_to_xml(messages):
    root = ET.Element("messages")
    for message in messages:
        msg_elem = ET.SubElement(root, "message")
        ET.SubElement(msg_elem, "id").text = str(message.id)
        ET.SubElement(msg_elem, "name").text = message.name
        ET.SubElement(msg_elem, "email").text = message.email
        ET.SubElement(msg_elem, "content").text = message.content
    return ET.tostring(root)


# CREATE
@csrf_exempt
def create_message(request):
    if request.method == "POST":
        tree = ET.fromstring(request.body)

        name = tree.find("name").text
        email = tree.find("email").text
        content = tree.find("content").text

        message = Message.objects.create(
            name=name,
            email=email,
            content=content
        )

        return HttpResponse(message_to_xml(message), content_type="application/xml")

    return HttpResponse("<error>Invalid Request</error>", content_type="application/xml", status=400)


# READ ALL
def get_messages(request):
    if request.method == "GET":
        messages = Message.objects.all()
        return HttpResponse(messages_to_xml(messages), content_type="application/xml")

    return HttpResponse("<error>Invalid Request</error>", content_type="application/xml", status=400)


# READ ONE
def get_message(request, pk):
    try:
        message = Message.objects.get(id=pk)
        return HttpResponse(message_to_xml(message), content_type="application/xml")
    except Message.DoesNotExist:
        return HttpResponse("<error>Not Found</error>", content_type="application/xml", status=404)


# UPDATE
@csrf_exempt
def update_message(request, pk):
    if request.method == "PUT":
        try:
            message = Message.objects.get(id=pk)
            tree = ET.fromstring(request.body)

            message.name = tree.find("name").text
            message.email = tree.find("email").text
            message.content = tree.find("content").text
            message.save()

            return HttpResponse("<status>Updated</status>", content_type="application/xml")
        except Message.DoesNotExist:
            return HttpResponse("<error>Not Found</error>", content_type="application/xml", status=404)

    return HttpResponse("<error>Invalid Request</error>", content_type="application/xml", status=400)


# DELETE
@csrf_exempt
def delete_message(request, pk):
    if request.method == "DELETE":
        try:
            message = Message.objects.get(id=pk)
            message.delete()
            return HttpResponse("<status>Deleted</status>", content_type="application/xml")
        except Message.DoesNotExist:
            return HttpResponse("<error>Not Found</error>", content_type="application/xml", status=404)

    return HttpResponse("<error>Invalid Request</error>", content_type="application/xml", status=400)