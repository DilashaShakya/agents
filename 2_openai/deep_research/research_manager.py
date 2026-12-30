from agents import Runner, trace, gen_trace_id
from search_agent import search_agent
from planner_agent import planner_agent, WebSearchItem, WebSearchPlan
from writer_agent import writer_agent, ReportData
from email_agent import email_agent
from clarifier_agent import clarifier_agent
from manager_agent import manager_agent
import asyncio
from agents import Runner, trace, gen_trace_id, ToolCallItem, ToolCallOutputItem

class ResearchManager:

    async def run(self, query: str, clarifications: str):
        """ Run the deep research process, yielding the status updates and the final report"""
        trace_id = gen_trace_id()
        with trace("Research trace", trace_id=trace_id):
            yield f"Starting research. Trace: https://platform.openai.com/traces/trace?trace_id={trace_id}"
            result = await Runner.run(
                manager_agent, f"Query: {query}\nClarifications:\n{clarifications}"
            )

            report_text = None
            writer_call_ids = set()
            for item in result.new_items:
                if isinstance(item, ToolCallItem) and item.tool_name == "writer_agent":
                    writer_call_ids.add(item.call_id)
                if isinstance(item, ToolCallOutputItem) and item.call_id in writer_call_ids:
                    report_text = item.output

            if hasattr(report_text, "markdown_report"):
                report_text = report_text.markdown_report
            elif report_text is not None:
                report_text = str(report_text)

            yield "Research complete"
            yield report_text or str(result.final_output)

            # search_plan = await self.plan_searches(query, clarifications)
            # yield f"Searches planned, starting {len(search_plan.searches)} searches..."     
            # search_results = await self.perform_searches(search_plan)
            # yield "Searches complete, writing report..."
            # report = await self.write_report(query, search_results)
            # yield "Report written, sending email..."
            # await self.send_email(report)
            # yield "Email sent, research complete"
            # yield report.markdown_report

    async def plan_searches(self, query: str, clarifications: str) -> WebSearchPlan:
        """ Plan the searches to perform for the query """
        result = await Runner.run(planner_agent, f"Query: {query}\nClarifications:\n{clarifications}",)
        return result.final_output

    async def perform_searches(self, search_plan: WebSearchPlan) -> list[str]:
        """ Perform the searches to perform for the query """
        tasks = [self.search(item) for item in search_plan.searches]
        return await asyncio.gather(*tasks)

    async def search(self, item: WebSearchItem) -> str | None:
        """ Perform a search for the query """
        input_message = f"Search term: {item.query}\nReason for searching: {item.reason}"
        result = await Runner.run(search_agent, input_message)
        return result.final_output

    async def clarify(self, query:str)-> list[str]:
        result = await Runner.run(clarifier_agent, f"Query: {query}")
        return result.final_output.questions
        

    async def write_report(self, query: str, search_results: list[str]) -> ReportData:
        """ Write the report for the query """
        input_message = f"Original query: {query}\nSummarized search results: {search_results}"
        result = await Runner.run(writer_agent, input_message)
        return result.final_output
    
    async def send_email(self, report: ReportData) -> None:
        await Runner.run(email_agent, report.markdown_report)