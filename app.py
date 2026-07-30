from services.context_builder import ContextBuilder


builder = ContextBuilder()

context = builder.build_context("C101")

print(context)