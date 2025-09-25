load("@aspect_rules_py//py:defs.bzl", "py_binary")
load("@grpc//bazel:python_rules.bzl", "py_grpc_library", "py_proto_library")
load("@pip//:requirements.bzl", "requirement")
load("@rules_proto//proto:defs.bzl", "proto_library")

proto_library(
    name = "user_proto",
    srcs = ["user.proto"],
)

py_proto_library(
    name = "user_py_pb2",
    deps = [":user_proto"],
)

py_grpc_library(
    name = "user_py_pb2_grpc",
    srcs = [":user_proto"],
    deps = [":user_py_pb2"],
)

py_binary(
    name = "user_factory",
    srcs = ["user_factory.py"],
    deps = [
      ":user_py_pb2",
      ":user_py_pb2_grpc",
      requirement("grpcio"),
    ],
)
