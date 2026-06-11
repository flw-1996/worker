from backend.vo.search import ReqVo
from backend.entity.base.Log import log
from backend.common.cost_time_decorator import cost_time_without_pre_log
from sqlalchemy.orm import Session
import os
import sys
import re

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.abspath(os.path.join(current_dir, ".."))
grandparent_dir = os.path.abspath(os.path.join(parent_dir, ".."))
grandgrandparent_dir = os.path.abspath(os.path.join(grandparent_dir, ".."))

for path in (current_dir, parent_dir, grandparent_dir, grandgrandparent_dir):
    if path not in sys.path:
        sys.path.append(path)


class GetStats():
    def __init__(self, db_managers):
        super().__init__()
        self.primary_db_manager = db_managers[0]
        sql_max_depth = "SET SESSION cte_max_recursion_depth = 1200;"
        sql_cmd = '''
        SELECT id, name, description, key_word, create_time, update_time
        FROM t_agent
        WHERE is_active IN (1, 2)
        ORDER BY create_time DESC;
        '''
        self.primary_db_manager.execute_update(sql_max_depth)
        res = self.primary_db_manager.execute_query(sql_cmd)
        if not res.success:
            raise Exception(f"Query failed: {res.error['message']}")
        self.agent_list = []
        agents = res.data
        for agent in agents:
            agent_name = agent.get("name")
            self.agent_list.append(agent_name)

    def get_total_agent_count(self):
        sql = """SELECT DISTINCT agent FROM t_user_kirocli_chat_history WHERE agent IS NOT NULL"""
        res = self.primary_db_manager.execute_query(sql)
        kiro_agents = set(r['agent'] for r in res.data) if res.success and res.data else set()
        return len(set(self.agent_list) | kiro_agents)

    def get_feedbackData(self, rating_order, duration):
        try:
            agent_raw_data = {}
            rating_totals = {rating: 0 for rating in rating_order}

            for agent in self.agent_list:
                try:
                    sql = f"""
                    SELECT
                    r.rating,
                    COUNT(t.id) AS total
                    FROM
                    (
                    SELECT 'Fair' AS rating UNION
                    SELECT 'Good' AS rating UNION
                    SELECT 'Poor' AS rating UNION
                    SELECT 'Excellent' AS rating UNION
                    SELECT 'Perfect' AS rating
                    ) AS r
                    LEFT JOIN
                    t_session_chat_history AS t
                    ON r.rating = t.rating
                    AND t.agent = "{agent}"
                    AND t.create_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                    GROUP BY r.rating;
                    """
                    res = self.primary_db_manager.execute_query(sql)
                    if not res.success:
                        raise RuntimeError(
                            f"[get_feedbackData] Query failed: {res.error.get('message', 'Unknown error')}")

                    rating_data = {item['rating']: item['total']
                                   for item in res.data}
                    agent_raw_data[agent] = [rating_data[rating]
                                             for rating in rating_order]

                    for i, rating in enumerate(rating_order):
                        rating_totals[rating] += agent_raw_data[agent][i]

                except Exception as e:
                    log.error(
                        f"[get_feedbackData] Error processing agent {agent}: {str(e)}")
                    continue

            agent_rate_list = []
            for agent in self.agent_list:
                try:
                    raw_values = agent_raw_data.get(
                        agent, [0]*len(rating_order))
                    percentage_values = []

                    for i, rating in enumerate(rating_order):
                        total = rating_totals[rating]
                        if total == 0:
                            percentage_values.append(0.0)
                        else:
                            percentage = (raw_values[i] / total) * 100
                            percentage_values.append(round(percentage, 2))

                    processed_agent = re.sub(
                        r' agent$', '', agent, flags=re.IGNORECASE)
                    agent_rate_list.append({
                        "name": processed_agent,
                        "values": percentage_values
                    })
                except Exception as e:
                    log.error(
                        f"[get_feedbackData] Error generating result for agent {agent}: {str(e)}")
                    continue

            return agent_rate_list

        except Exception as e:
            log.error(f"[get_feedbackData] System error: {str(e)}")
            return []

    def get_feedbackDataRadar(self, rating_order, duration):
        try:
            agent_rate_list = []
            for agent in self.agent_list:
                try:
                    sql = f"""
                    SELECT
                    r.rating,
                    COUNT(t.id) AS total
                    FROM
                    (
                    SELECT 'Fair' AS rating UNION
                    SELECT 'Good' AS rating UNION
                    SELECT 'Poor' AS rating UNION
                    SELECT 'Excellent' AS rating UNION
                    SELECT 'Perfect' AS rating
                    ) AS r
                    LEFT JOIN
                    t_session_chat_history AS t
                    ON r.rating = t.rating
                    AND t.agent = "{agent}"
                    AND t.create_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                    GROUP BY r.rating;
                    """
                    res = self.primary_db_manager.execute_query(sql)
                    if not res.success:
                        raise RuntimeError(
                            f"[get_feedbackDataRadar] Query failed: {res.error.get('message', 'Unknown error')}")

                    rating_data = {item['rating']: item['total']
                                   for item in res.data}
                    counts = [rating_data.get(rating, 0)
                              for rating in rating_order]

                    processed_agent = re.sub(
                        r' agent$', '', agent, flags=re.IGNORECASE)
                    agent_rate_list.append({
                        "name": processed_agent,
                        "values": counts
                    })
                except Exception as e:
                    log.error(
                        f"[get_feedbackDataRadar] Error processing agent {agent}: {str(e)}")
                    continue

            return agent_rate_list

        except Exception as e:
            log.error(f"[get_feedbackDataRadar] System error: {str(e)}")
            return []

    def get_aveRateData(self, rating_order, duration):
        try:
            sql =f"""
            SELECT
                SUM(CASE WHEN rating = 'Fair' THEN 1 ELSE 0 END) AS fair_count,
                SUM(CASE WHEN rating = 'Good' THEN 1 ELSE 0 END) AS good_count,
                SUM(CASE WHEN rating = 'Poor' THEN 1 ELSE 0 END) AS poor_count,
                SUM(CASE WHEN rating = 'Perfect' THEN 1 ELSE 0 END) AS perfect_count,
                SUM(CASE WHEN rating = 'Excellent' THEN 1 ELSE 0 END) AS excellent_count,

                SUM(CASE WHEN rating IN {rating_order} THEN 1 ELSE 0 END) AS total_ratings,

                ROUND(
                    SUM(
                    CASE rating
                        WHEN 'Fair' THEN 2
                        WHEN 'Good' THEN 3
                        WHEN 'Poor' THEN 1
                        WHEN 'Perfect' THEN 5
                        WHEN 'Excellent' THEN 4
                        ELSE 0
                    END
                    ) / NULLIF(
                    SUM(CASE WHEN rating IN {rating_order} THEN 1 ELSE 0 END),
                    0
                    ),
                    2
                ) AS average_score
            FROM t_session_chat_history
            WHERE
                create_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                AND agent IN {tuple(self.agent_list) if len(self.agent_list) > 1 else f"('{self.agent_list[0]}')"}
                AND rating IN {rating_order}
                AND agent IS NOT NULL;
            """
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(
                    f"[get_aveRateData] Query failed: {res.error.get('message', 'Unknown error')}")

            try:
                average_score = res.data[0]['average_score']
                resp = float(average_score) if average_score is not None else 0.0
                return resp
            except (KeyError, IndexError, ValueError, TypeError) as e:
                log.error(f"[get_aveRateData] Error parsing result: {str(e)}")
                return 0.0

        except Exception as e:
            log.error(f"[get_aveRateData] System error: {str(e)}")
            return 0.0

    def get_agentRate(self, rating_order, duration):
        try:
            if not isinstance(duration, int) or duration <= 0:
                raise ValueError(
                    "[get_agentRate] Duration must be a positive integer")

            sql = f"""
            SELECT
                agent AS name,
                COUNT(rating) AS rate_count
            FROM t_session_chat_history
            WHERE create_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                AND rating IN {rating_order}
                AND agent IS NOT NULL
                AND agent IN {tuple(self.agent_list) if len(self.agent_list) > 1 else f"('{self.agent_list[0]}')"}
            GROUP BY agent;
            """

            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(
                    f"[get_agentRate] SQL query failed: {res.error.get('message', 'Unknown error')}")

            resp = []
            for item in res.data:
                try:
                    agent_name = item.get('name', '').strip() if isinstance(
                        item.get('name'), str) else ''
                    processed_agent = re.sub(
                        r' agent$', '', agent_name, flags=re.IGNORECASE).strip()
                    rate_count = item.get('rate_count')
                    if rate_count is not None:
                        resp.append({
                            "name": processed_agent,
                            "values": [int(rate_count)]
                        })
                except (KeyError, ValueError, TypeError) as e:
                    log.error(
                        f"[get_agentRate] Data processing error for agent {agent_name or 'unknown'}: {str(e)}")
                    continue

            return resp if resp else [{
                "name": "No agents found",
                "values": [0]
            }]

        except Exception as e:
            log.error(f"[get_agentRate] System error: {str(e)}")
            return []

        except Exception as e:
            log.error(f"[get_agentRate] System error: {str(e)}")
            return []

    def get_agentRateTrend(self, duration):
        try:
            if not hasattr(self, 'agent_list'):
                raise AttributeError(
                    "[get_agentRateTrend] Agent list not initialized")

            series = []
            common_time = None

            for idx, agent in enumerate(self.agent_list):
                try:
                    if duration not in (1, 7, 30, 90, 180, 360, 1080):
                        raise ValueError(
                            f"[get_agentRateTrend] Invalid duration: {duration}. Supported values: 30, 90, 180, 360, 1080 days")

                    if duration in (1, 7, 30):
                        date_expr = "d.date AS time_start"
                        range_start = f"CURDATE() - INTERVAL ({duration} - 1) DAY"
                        increment = "1 DAY"
                        range_end = "CURDATE() + INTERVAL 1 DAY"
                        join_condition = "DATE(t.create_time) = d.date"
                    elif duration in (90, 180, 360):
                        date_expr = "DATE_FORMAT(d.date, '%Y-%m-%d') AS time_start"
                        range_start = f"DATE(CURDATE() - INTERVAL ({duration} - 1) DAY - INTERVAL WEEKDAY(CURDATE() - INTERVAL ({duration} - 1) DAY) DAY)"
                        increment = "1 WEEK"
                        range_end = "CURDATE() - INTERVAL WEEKDAY(CURDATE()) DAY"
                        join_condition = "DATE(t.create_time) - INTERVAL WEEKDAY(DATE(t.create_time)) DAY = d.date"
                    elif duration == 1080:
                        date_expr = "DATE_FORMAT(d.date, '%Y-%m') AS time_start"
                        range_start = f"DATE_FORMAT(CURDATE() - INTERVAL ({duration} - 1) DAY, '%Y-%m-01')"
                        increment = "1 MONTH"
                        range_end = "CURDATE() + INTERVAL 1 DAY"
                        join_condition = "DATE_FORMAT(DATE(t.create_time), '%Y-%m-01') = d.date"

                    sql = f"""
                        WITH RECURSIVE date_range AS (
                            SELECT {range_start} AS date
                            UNION ALL
                            SELECT date + INTERVAL {increment}
                            FROM date_range
                            WHERE date + INTERVAL {increment} < {range_end}
                        )
                        SELECT
                            {date_expr},
                            CAST(COALESCE(COUNT(t.rating), 0) AS UNSIGNED) AS rating_count
                        FROM date_range d
                        LEFT JOIN t_session_chat_history t
                            ON {join_condition}
                            AND t.agent = '{agent}'
                            AND t.rating IS NOT NULL
                        GROUP BY d.date
                        ORDER BY d.date;
                    """

                    res = self.primary_db_manager.execute_query(sql)
                    if not res.success:
                        raise RuntimeError(
                            f"[get_agentRateTrend] Database query failed for agent {agent}: {res.error.get('message', 'Unknown error')}")

                    time_array = []
                    count_array = []
                    for item in res.data:
                        try:
                            time_str = f"{item['time_start']}"
                            time_array.append(time_str)
                            count_array.append(int(item['rating_count']))
                        except (KeyError, ValueError) as e:
                            log.error(
                                f"[get_agentRateTrend] Data format error in result set for agent {agent}: {str(e)}")
                            continue

                    if common_time is None:
                        common_time = time_array

                    processed_agent = re.sub(
                        r' agent$', '', agent, flags=re.IGNORECASE)
                    series.append({
                        "name": processed_agent,
                        "group": "a",
                        "values": count_array
                    })

                except re.error as e:
                    log.error(
                        f"[get_agentRateTrend] Regex processing error for agent {agent}: {str(e)}")
                    series.append({
                        "name": agent,
                        "group": "a",
                        "values": []
                    })
                except Exception as e:
                    log.error(
                        f"[get_agentRateTrend] Error processing agent {agent}: {str(e)}")
                    series.append({
                        "name": agent,
                        "group": "a",
                        "values": []
                    })

            return {
                "series": series,
                "common": common_time if common_time else []
            }

        except AttributeError as e:
            log.error(f"[get_agentRateTrend] Initialization error: {str(e)}")
            return {"series": [], "common": []}
        except Exception as e:
            log.error(f"[get_agentRateTrend] System error: {str(e)}")
            return {"series": [], "common": []}

    def get_agentQuestionTrend(self, duration):
        try:
            if not hasattr(self, 'agent_list'):
                raise AttributeError("[get_agentQuestionTrend] Agent list not initialized")

            series = []
            common_time = None

            for agent in self.agent_list:
                try:
                    if duration in (1, 7, 30):
                        date_expr = "d.date AS time_start"
                        range_start = f"CURDATE() - INTERVAL ({duration} - 1) DAY"
                        increment = "1 DAY"
                        range_end = "CURDATE() + INTERVAL 1 DAY"
                        join_condition = "DATE(t.create_time) = d.date"
                    elif duration in (90, 180, 360):
                        date_expr = "DATE_FORMAT(d.date, '%Y-%m-%d') AS time_start"
                        range_start = f"DATE(CURDATE() - INTERVAL ({duration} - 1) DAY - INTERVAL WEEKDAY(CURDATE() - INTERVAL ({duration} - 1) DAY) DAY)"
                        increment = "1 WEEK"
                        range_end = "CURDATE() - INTERVAL WEEKDAY(CURDATE()) DAY"
                        join_condition = "DATE(t.create_time) - INTERVAL WEEKDAY(DATE(t.create_time)) DAY = d.date"
                    elif duration == 1080:
                        date_expr = "DATE_FORMAT(d.date, '%Y-%m') AS time_start"
                        range_start = f"DATE_FORMAT(CURDATE() - INTERVAL ({duration} - 1) DAY, '%Y-%m-01')"
                        increment = "1 MONTH"
                        range_end = "CURDATE() + INTERVAL 1 DAY"
                        join_condition = "DATE_FORMAT(DATE(t.create_time), '%Y-%m-01') = d.date"
                    else:
                        raise ValueError(f"[get_agentQuestionTrend] Invalid duration: {duration}")

                    sql = f"""
                        WITH RECURSIVE date_range AS (
                            SELECT {range_start} AS date
                            UNION ALL
                            SELECT date + INTERVAL {increment}
                            FROM date_range
                            WHERE date + INTERVAL {increment} < {range_end}
                        )
                        SELECT
                            {date_expr},
                            CAST(COALESCE(COUNT(t.id), 0) AS UNSIGNED) AS question_count
                        FROM date_range d
                        LEFT JOIN t_session_chat_history t
                            ON {join_condition}
                            AND t.agent = '{agent}'
                            AND t.question_context IS NOT NULL
                            AND t.question_context != ''
                        GROUP BY d.date
                        ORDER BY d.date;
                    """

                    res = self.primary_db_manager.execute_query(sql)
                    if not res.success:
                        raise RuntimeError(f"[get_agentQuestionTrend] Query failed for agent {agent}: {res.error.get('message', 'Unknown error')}")

                    time_array = []
                    count_array = []
                    for item in res.data:
                        time_array.append(str(item['time_start']))
                        count_array.append(int(item['question_count']))

                    if common_time is None:
                        common_time = time_array

                    processed_agent = re.sub(r' agent$', '', agent, flags=re.IGNORECASE)
                    series.append({"name": processed_agent, "group": "a", "values": count_array})

                except Exception as e:
                    log.error(f"[get_agentQuestionTrend] Error for agent {agent}: {str(e)}")
                    series.append({"name": agent, "group": "a", "values": []})

            return {"series": series, "common": common_time if common_time else []}

        except Exception as e:
            log.error(f"[get_agentQuestionTrend] System error: {str(e)}")
            return {"series": [], "common": []}

    def get_agentAverageGrade(self, duration):
        try:
            if not hasattr(self, 'agent_list'):
                raise AttributeError(
                    "[get_agentAverageGrade] Agent list not initialized")

            agent_list = []
            agent_ave_grade = []

            for agent in self.agent_list:
                try:
                    sql = f"""
                        SELECT
                        AVG(CASE
                            WHEN t.rating = 'Poor' THEN 1
                            WHEN t.rating = 'Fair' THEN 2
                            WHEN t.rating = 'Good' THEN 3
                            WHEN t.rating = 'Excellent' THEN 4
                            WHEN t.rating = 'Perfect' THEN 5
                            ELSE NULL
                        END) AS average_rating
                        FROM
                        t_session_chat_history AS t
                        WHERE
                        t.agent = "{agent}"
                        AND t.create_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                        AND t.rating IN ('Poor', 'Fair', 'Good', 'Excellent', 'Perfect');
                    """

                    res = self.primary_db_manager.execute_query(sql)
                    if not res.success:
                        raise RuntimeError(
                            f"[get_agentAverageGrade] Database query failed for agent {agent}: {res.error.get('message', 'Unknown error')}")

                    processed_agent = re.sub(
                        r' agent$', '', agent, flags=re.IGNORECASE)
                    agent_list.append(processed_agent)

                    average_rating = round(
                        res.data[0]['average_rating'], 2) if res.data and res.data[0]['average_rating'] is not None else None
                    agent_ave_grade.append(
                        average_rating if average_rating is not None else 0)

                except re.error as e:
                    log.error(
                        f"[get_agentAverageGrade] Regex processing error for agent {agent}: {str(e)}")
                    agent_list.append(agent)
                    agent_ave_grade.append(0)
                except (IndexError, KeyError) as e:
                    log.error(
                        f"[get_agentAverageGrade] Data format mismatch for agent {agent}: {str(e)}")
                    agent_ave_grade.append(0)
                except Exception as e:
                    log.error(
                        f"[get_agentAverageGrade] Unexpected error processing agent {agent}: {str(e)}")
                    agent_ave_grade.append(0)

            return {
                "common": agent_list,
                "series": [{"name": "Grade", "values": agent_ave_grade}]
            }

        except AttributeError as e:
            log.error(
                f"[get_agentAverageGrade] Initialization error: {str(e)}")
            return {"common": [], "series": [{"name": "Grade", "values": []}]}
        except Exception as e:
            log.error(
                f"[get_agentAverageGrade] Critical system error: {str(e)}")
            return {"common": [], "series": [{"name": "Grade", "values": []}]}

    def get_rateCount(self, rating_order, duration):
        try:
            sql = f'''
            SELECT COUNT(*) AS valid_rating_total
            FROM t_session_chat_history
            WHERE
                rating IS NOT NULL
                AND rating IN {rating_order}
                AND create_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                AND agent IS NOT NULL
                AND agent IN {tuple(self.agent_list) if len(self.agent_list) > 1 else f"('{self.agent_list[0]}')"};
            '''
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(
                    f"[get_rateCount] Query failed: {res.error.get('message', 'Unknown error')}")

            try:
                resp = int(res.data[0]['valid_rating_total'])
                return resp
            except (KeyError, IndexError, ValueError) as e:
                log.error(f"[get_rateCount] Error parsing result: {str(e)}")
                return 0

        except Exception as e:
            log.error(f"[get_rateCount] System error: {str(e)}")
            return 0
    def get_agentRateCountWeek(self, rating_order):
        try:
            result = []

            for agent in self.agent_list:
                try:
                    sql = f"""
                        SELECT
                            r.rating,
                            COUNT(t.id) AS total
                        FROM
                        (
                            SELECT 'Poor' AS rating UNION
                            SELECT 'Fair' AS rating UNION
                            SELECT 'Good' AS rating UNION
                            SELECT 'Excellent' AS rating UNION
                            SELECT 'Perfect' AS rating
                        ) AS r
                        LEFT JOIN
                        t_session_chat_history AS t
                        ON r.rating = t.rating
                        AND t.agent = "{agent}"
                        AND t.create_time >= DATE_SUB(CURDATE(), INTERVAL 7 DAY)
                        GROUP BY r.rating;
                    """
                    res = self.primary_db_manager.execute_query(sql)
                    if not res.success:
                        raise RuntimeError(
                            f"[get_agentRateCountWeek] Query failed for agent {agent}: {res.error.get('message', 'Unknown error')}")

                    rating_data = {item['rating']: item['total'] for item in res.data}
                    agent_entry = {"agent": agent}
                    for rating in rating_order:
                        agent_entry[rating.lower()] = rating_data.get(rating, 0)
                    result.append(agent_entry)

                except Exception as e:
                    log.error(
                        f"[get_agentRateCountWeek] Error processing agent {agent}: {str(e)}")
                    continue

            return result

        except Exception as e:
            log.error(f"[get_agentRateCountWeek] System error: {str(e)}")
            return []

    def get_commentCount(self, duration):
        try:
            sql = f'''
            SELECT COUNT(*) AS non_empty_comment_total
            FROM t_session_chat_history
            WHERE
            comment IS NOT NULL
            AND TRIM(comment) != ''
            AND agent IN {tuple(self.agent_list) if len(self.agent_list) > 1 else f"('{self.agent_list[0]}')"}
            AND create_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY);
            '''
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(
                    f"[get_commentCount] Query failed: {res.error.get('message', 'Unknown error')}")

            try:
                resp = int(res.data[0]['non_empty_comment_total'])
                return resp
            except (KeyError, IndexError, ValueError) as e:
                log.error(f"[get_commentCount] Error parsing result: {str(e)}")
                return 0

        except Exception as e:
            log.error(f"[get_commentCount] System error: {str(e)}")
            return 0

    def get_agentComment(self, duration):
        try:
            sql = f"""
            SELECT
                agent AS name,
                COUNT(comment) AS comment_count
            FROM t_session_chat_history
            WHERE
                create_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                AND comment IS NOT NULL
                AND agent IN {tuple(self.agent_list) if len(self.agent_list) > 1 else f"('{self.agent_list[0]}')"}
                AND comment != ''
            GROUP BY agent;
            """
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(
                    f"[get_agentComment] Query failed: {res.error.get('message', 'Unknown error')}")

            resp = []
            for item in res.data:
                try:
                    processed_agent = re.sub(
                        r' agent$', '', item['name'], flags=re.IGNORECASE)
                    resp.append({
                        "name": processed_agent,
                        "values": [int(item['comment_count'])]
                    })
                except (KeyError, ValueError) as e:
                    log.error(
                        f"[get_agentComment] Error processing agent {item.get('name', 'unknown')}: {str(e)}")
                    continue

            return resp

        except Exception as e:
            log.error(f"[get_agentComment] System error: {str(e)}")
            return []

    @cost_time_without_pre_log
    def get_feedback_grade(self, req: ReqVo.FeedbackDuration):
        RATING_ORDER = ['Poor', 'Fair', 'Good', 'Excellent', 'Perfect']
        RATING_SET = tuple(RATING_ORDER)
        duration_map = {
            0: 30,
            1: 90,
            2: 180,
            3: 360,
            4: 1080,
            5: 1,
            6: 7
        }
        duration = duration_map.get(req.selectedDropdownValue, 1080)

        try:
            average_rate = self.get_aveRateData(RATING_SET, duration)
            return {
                "agentComment": {"series": self.get_agentComment(duration)},
                "feedbackData": {
                    "common": RATING_ORDER,
                    "series": self.get_feedbackData(RATING_ORDER, duration)
                },
                "feedbackDataRadar": {
                    "common": RATING_ORDER,
                    "series": self.get_feedbackDataRadar(RATING_ORDER, duration)
                },
                "agentRate": {"series": self.get_agentRate(RATING_SET, duration)},
                "agentRateTrend": self.get_agentRateTrend(duration),
                "aveRateData": average_rate,
                "aveRateHunData": round((average_rate or 0) / 5.0 * 100, 1),
                "rateCount": self.get_rateCount(RATING_SET, duration),
                "commentCount": self.get_commentCount(duration),
                "agentAverageGrade": self.get_agentAverageGrade(duration),
                "agentRateWeek": self.get_agentRateCountWeek(RATING_ORDER)
            }
        except Exception as e:
            log.error(f"获取反馈数据失败: {str(e)}")
            return {
                "agentComment": {"series": []},
                "feedbackData": {"common": RATING_ORDER, "series": []},
                "feedbackDataRadar": {"common": RATING_ORDER, "series": []},
                "agentRate": {"series": []},
                "agentRateTrend": {"series": [], "common": []},
                "aveRateData": 0,
                "aveRateHunData": 0,
                "rateCount": 0,
                "commentCount": 0,
                "agentAverageGrade": {"common": [], "series": []},
                "agentRateWeek": []
            }

    def get_visitCount(self, duration):
        try:
            sql = f"""
                SELECT
                    COUNT(*) AS login_count
                FROM t_sys_user_login_log
                WHERE
                    login_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY);
            """
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(
                    f"[get_visitCount] Query failed: {res.error.get('message', 'Unknown error')}")

            try:
                resp = int(res.data[0]['login_count'])
                return resp
            except (KeyError, IndexError, ValueError) as e:
                log.error(f"[get_visitCount] Error parsing result: {str(e)}")
                return 0

        except Exception as e:
            log.error(f"[get_visitCount] System error: {str(e)}")
            return 0

    def get_webUserCount(self, duration):
        try:
            sql = f"""
                SELECT COUNT(DISTINCT eid) AS user_count
                FROM t_sys_user_login_log
                WHERE login_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY);
            """
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_webUserCount] Query failed: {res.error.get('message', 'Unknown error')}")
            return int(res.data[0]['user_count'])
        except Exception as e:
            log.error(f"[get_webUserCount] System error: {str(e)}")
            return 0

    def get_kiroUserCount(self, duration):
        try:
            sql = f"""
                SELECT COUNT(DISTINCT user) AS user_count
                FROM (
                    SELECT user FROM t_user_kirocli_chat_history WHERE start_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                    UNION ALL
                    SELECT user FROM t_user_kirocli_agent_log WHERE open_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                ) AS combined;
            """
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_kiroUserCount] Query failed: {res.error.get('message', 'Unknown error')}")
            return int(res.data[0]['user_count'])
        except Exception as e:
            log.error(f"[get_kiroUserCount] System error: {str(e)}")
            return 0

    def get_kiroQuestionCount(self, duration):
        try:
            sql = f"""
                SELECT COUNT(*) AS question_count
                FROM t_user_kirocli_chat_history
                WHERE start_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY);
            """
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_kiroQuestionCount] Query failed: {res.error.get('message', 'Unknown error')}")
            return int(res.data[0]['question_count'])
        except Exception as e:
            log.error(f"[get_kiroQuestionCount] System error: {str(e)}")
            return 0

    def get_kiroSessionCount(self, duration):
        try:
            sql = f"""
                SELECT COUNT(DISTINCT session_id) AS cnt
                FROM (
                    SELECT session_id FROM t_user_kirocli_chat_history WHERE start_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                    UNION
                    SELECT session_id FROM t_user_kirocli_agent_log WHERE open_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                ) AS combined;
            """
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_kiroSessionCount] Query failed: {res.error.get('message', 'Unknown error')}")
            return int(res.data[0]['cnt'])
        except Exception as e:
            log.error(f"[get_kiroSessionCount] System error: {str(e)}")
            return 0

    def get_kiroSessionQuestionCount(self, duration):
        try:
            sql = f"""
                SELECT COUNT(DISTINCT session_id) AS cnt
                FROM t_user_kirocli_chat_history
                WHERE start_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY);
            """
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_kiroSessionQuestionCount] Query failed: {res.error.get('message', 'Unknown error')}")
            return int(res.data[0]['cnt'])
        except Exception as e:
            log.error(f"[get_kiroSessionQuestionCount] System error: {str(e)}")
            return 0

    def get_kiroQuestionForAgent(self, duration):
        try:
            sql = f"""
                SELECT agent, COUNT(*) AS cnt
                FROM t_user_kirocli_chat_history
                WHERE start_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                GROUP BY agent
                ORDER BY cnt DESC;
            """
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_kiroQuestionForAgent] Query failed: {res.error.get('message', 'Unknown error')}")
            agents = [r['agent'] for r in res.data]
            values = [int(r['cnt']) for r in res.data]
            return {"common": agents, "series": [{"name": "Questions", "values": values}]}
        except Exception as e:
            log.error(f"[get_kiroQuestionForAgent] System error: {str(e)}")
            return {"common": [], "series": []}

    def get_kiroUserForAgent(self, duration):
        try:
            sql = f"""
                SELECT agent, COUNT(DISTINCT user) AS cnt
                FROM (
                    SELECT agent, user FROM t_user_kirocli_chat_history
                    WHERE start_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                    UNION ALL
                    SELECT agent, user FROM t_user_kirocli_agent_log
                    WHERE open_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                ) AS combined
                GROUP BY agent
                ORDER BY cnt DESC;
            """
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_kiroUserForAgent] Query failed: {res.error.get('message', 'Unknown error')}")
            agents = [r['agent'] for r in res.data]
            values = [int(r['cnt']) for r in res.data]
            return {"common": agents, "series": [{"name": "Users", "values": values}]}
        except Exception as e:
            log.error(f"[get_kiroUserForAgent] System error: {str(e)}")
            return {"common": [], "series": []}

    def get_kiroSessionForAgent(self, duration):
        try:
            sql = f"""
                SELECT agent, COUNT(DISTINCT session_id) AS cnt
                FROM (
                    SELECT agent, session_id FROM t_user_kirocli_chat_history
                    WHERE start_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                    UNION ALL
                    SELECT agent, session_id FROM t_user_kirocli_agent_log
                    WHERE open_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                ) AS combined
                GROUP BY agent
                ORDER BY cnt DESC;
            """
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_kiroSessionForAgent] Query failed: {res.error.get('message', 'Unknown error')}")
            agents = [r['agent'] for r in res.data]
            values = [int(r['cnt']) for r in res.data]
            return {"common": agents, "series": [{"name": "Sessions", "values": values}]}
        except Exception as e:
            log.error(f"[get_kiroSessionForAgent] System error: {str(e)}")
            return {"common": [], "series": []}

    def get_kiroSessionChatOnlyForAgent(self, duration):
        try:
            sql = f"""
                SELECT agent, COUNT(DISTINCT session_id) AS cnt
                FROM t_user_kirocli_chat_history
                WHERE start_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                GROUP BY agent
                ORDER BY cnt DESC;
            """
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_kiroSessionChatOnlyForAgent] Query failed: {res.error.get('message', 'Unknown error')}")
            agents = [r['agent'] for r in res.data]
            values = [int(r['cnt']) for r in res.data]
            return {"common": agents, "series": [{"name": "Sessions", "values": values}]}
        except Exception as e:
            log.error(f"[get_kiroSessionChatOnlyForAgent] System error: {str(e)}")
            return {"common": [], "series": []}

    def _kiro_trend_sql(self, duration, count_expr):
        if duration == 30:
            return f'''
            SELECT d.date AS time_start, CAST(COALESCE({count_expr}, 0) AS UNSIGNED) AS count_total
            FROM (
                WITH RECURSIVE date_range AS (
                    SELECT CURDATE() - INTERVAL {duration-1} DAY AS date
                    UNION ALL SELECT date + INTERVAL 1 DAY FROM date_range WHERE date < CURDATE()
                ) SELECT date FROM date_range
            ) AS d
            LEFT JOIN t_user_kirocli_chat_history t ON DATE(t.start_time) = d.date
            GROUP BY d.date ORDER BY d.date;
            '''
        elif duration in (90, 180, 360):
            return f'''
            SELECT DATE_FORMAT(w.week_start, '%Y-%m-%d') AS time_start, CAST(COALESCE({count_expr}, 0) AS UNSIGNED) AS count_total
            FROM (
                WITH RECURSIVE week_range AS (
                    SELECT DATE(CURDATE() - INTERVAL {duration-1} DAY - INTERVAL WEEKDAY(CURDATE() - INTERVAL {duration-1} DAY) DAY) AS week_start
                    UNION ALL SELECT week_start + INTERVAL 1 WEEK FROM week_range
                    WHERE week_start + INTERVAL 1 WEEK < CURDATE() - INTERVAL WEEKDAY(CURDATE()) DAY
                ) SELECT week_start FROM week_range
            ) AS w
            LEFT JOIN t_user_kirocli_chat_history t
                ON DATE(t.start_time) >= w.week_start AND DATE(t.start_time) < w.week_start + INTERVAL 1 WEEK
            GROUP BY w.week_start ORDER BY w.week_start;
            '''
        else:
            return f'''
            SELECT m.month_start AS time_start, CAST(COALESCE({count_expr}, 0) AS UNSIGNED) AS count_total
            FROM (
                WITH RECURSIVE month_range AS (
                    SELECT DATE_FORMAT(CURDATE() - INTERVAL {duration-1} DAY, '%Y-%m-01') AS month_start
                    UNION ALL SELECT DATE_FORMAT(month_start + INTERVAL 1 MONTH, '%Y-%m-01') FROM month_range
                    WHERE month_start < DATE_FORMAT(CURDATE(), '%Y-%m-01')
                ) SELECT month_start FROM month_range
            ) AS m
            LEFT JOIN t_user_kirocli_chat_history t
                ON DATE(t.start_time) >= m.month_start AND DATE(t.start_time) < DATE_FORMAT(m.month_start + INTERVAL 1 MONTH, '%Y-%m-01')
            GROUP BY m.month_start ORDER BY m.month_start;
            '''

    def get_kiroSessionCountTrend(self, duration):
        try:
            sql = self._kiro_trend_sql(duration, "COUNT(DISTINCT t.session_id)")
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_kiroSessionCountTrend] Query failed: {res.error.get('message', 'Unknown error')}")
            time_array = [str(r['time_start']) for r in res.data]
            count_array = [int(r['count_total']) for r in res.data]
            return {"series": [{"name": "Session", "group": "a", "values": count_array}], "common": time_array}
        except Exception as e:
            log.error(f"[get_kiroSessionCountTrend] System error: {str(e)}")
            return {"series": [], "common": []}

    def get_kiroQuestionCountTrend(self, duration):
        try:
            sql = self._kiro_trend_sql(duration, "COUNT(t.id)")
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_kiroQuestionCountTrend] Query failed: {res.error.get('message', 'Unknown error')}")
            time_array = [str(r['time_start']) for r in res.data]
            count_array = [int(r['count_total']) for r in res.data]
            return {"series": [{"name": "Question", "group": "a", "values": count_array}], "common": time_array}
        except Exception as e:
            log.error(f"[get_kiroQuestionCountTrend] System error: {str(e)}")
            return {"series": [], "common": []}

    def get_kiroUserCountTrend(self, duration):
        try:
            if duration in (1, 7, 30):
                sql = f'''
                SELECT d.date AS time_start, CAST(COALESCE(COUNT(DISTINCT t.user), 0) AS UNSIGNED) AS count_total
                FROM (
                    WITH RECURSIVE date_range AS (
                        SELECT CURDATE() - INTERVAL {duration-1} DAY AS date
                        UNION ALL SELECT date + INTERVAL 1 DAY FROM date_range WHERE date < CURDATE()
                    ) SELECT date FROM date_range
                ) AS d
                LEFT JOIN (
                    SELECT user, DATE(start_time) AS dt FROM t_user_kirocli_chat_history
                    UNION ALL
                    SELECT user, DATE(open_time) AS dt FROM t_user_kirocli_agent_log
                ) t ON t.dt = d.date
                GROUP BY d.date ORDER BY d.date;
                '''
            elif duration in (90, 180, 360):
                sql = f'''
                SELECT DATE_FORMAT(w.week_start, '%Y-%m-%d') AS time_start, CAST(COALESCE(COUNT(DISTINCT t.user), 0) AS UNSIGNED) AS count_total
                FROM (
                    WITH RECURSIVE week_range AS (
                        SELECT DATE(CURDATE() - INTERVAL {duration-1} DAY - INTERVAL WEEKDAY(CURDATE() - INTERVAL {duration-1} DAY) DAY) AS week_start
                        UNION ALL SELECT week_start + INTERVAL 1 WEEK FROM week_range
                        WHERE week_start + INTERVAL 1 WEEK < CURDATE() - INTERVAL WEEKDAY(CURDATE()) DAY
                    ) SELECT week_start FROM week_range
                ) AS w
                LEFT JOIN (
                    SELECT user, DATE(start_time) AS dt FROM t_user_kirocli_chat_history
                    UNION ALL
                    SELECT user, DATE(open_time) AS dt FROM t_user_kirocli_agent_log
                ) t ON t.dt >= w.week_start AND t.dt < w.week_start + INTERVAL 1 WEEK
                GROUP BY w.week_start ORDER BY w.week_start;
                '''
            else:
                sql = f'''
                SELECT m.month_start AS time_start, CAST(COALESCE(COUNT(DISTINCT t.user), 0) AS UNSIGNED) AS count_total
                FROM (
                    WITH RECURSIVE month_range AS (
                        SELECT DATE_FORMAT(CURDATE() - INTERVAL {duration-1} DAY, '%Y-%m-01') AS month_start
                        UNION ALL SELECT DATE_FORMAT(month_start + INTERVAL 1 MONTH, '%Y-%m-01') FROM month_range
                        WHERE month_start < DATE_FORMAT(CURDATE(), '%Y-%m-01')
                    ) SELECT month_start FROM month_range
                ) AS m
                LEFT JOIN (
                    SELECT user, DATE(start_time) AS dt FROM t_user_kirocli_chat_history
                    UNION ALL
                    SELECT user, DATE(open_time) AS dt FROM t_user_kirocli_agent_log
                ) t ON t.dt >= m.month_start AND t.dt < DATE_FORMAT(m.month_start + INTERVAL 1 MONTH, '%Y-%m-01')
                GROUP BY m.month_start ORDER BY m.month_start;
                '''
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_kiroUserCountTrend] Query failed: {res.error.get('message', 'Unknown error')}")
            time_array = [str(r['time_start']) for r in res.data]
            count_array = [int(r['count_total']) for r in res.data]
            return {"series": [{"name": "User", "group": "a", "values": count_array}], "common": time_array}
        except Exception as e:
            log.error(f"[get_kiroUserCountTrend] System error: {str(e)}")
            return {"series": [], "common": []}

    def get_kiroVisitorCountTrend(self, duration):
        try:
            if duration in (1, 7, 30):
                sql = f'''
                SELECT d.date AS time_start, CAST(COALESCE(COUNT(DISTINCT t.session_id), 0) AS UNSIGNED) AS count_total
                FROM (
                    WITH RECURSIVE date_range AS (
                        SELECT CURDATE() - INTERVAL {duration-1} DAY AS date
                        UNION ALL SELECT date + INTERVAL 1 DAY FROM date_range WHERE date < CURDATE()
                    ) SELECT date FROM date_range
                ) AS d
                LEFT JOIN (
                    SELECT session_id, DATE(start_time) AS dt FROM t_user_kirocli_chat_history
                    UNION ALL
                    SELECT session_id, DATE(open_time) AS dt FROM t_user_kirocli_agent_log
                ) t ON t.dt = d.date
                GROUP BY d.date ORDER BY d.date;
                '''
            elif duration in (90, 180, 360):
                sql = f'''
                SELECT DATE_FORMAT(w.week_start, '%Y-%m-%d') AS time_start, CAST(COALESCE(COUNT(DISTINCT t.session_id), 0) AS UNSIGNED) AS count_total
                FROM (
                    WITH RECURSIVE week_range AS (
                        SELECT DATE(CURDATE() - INTERVAL {duration-1} DAY - INTERVAL WEEKDAY(CURDATE() - INTERVAL {duration-1} DAY) DAY) AS week_start
                        UNION ALL SELECT week_start + INTERVAL 1 WEEK FROM week_range
                        WHERE week_start + INTERVAL 1 WEEK < CURDATE() - INTERVAL WEEKDAY(CURDATE()) DAY
                    ) SELECT week_start FROM week_range
                ) AS w
                LEFT JOIN (
                    SELECT session_id, DATE(start_time) AS dt FROM t_user_kirocli_chat_history
                    UNION ALL
                    SELECT session_id, DATE(open_time) AS dt FROM t_user_kirocli_agent_log
                ) t ON t.dt >= w.week_start AND t.dt < w.week_start + INTERVAL 1 WEEK
                GROUP BY w.week_start ORDER BY w.week_start;
                '''
            else:
                sql = f'''
                SELECT m.month_start AS time_start, CAST(COALESCE(COUNT(DISTINCT t.session_id), 0) AS UNSIGNED) AS count_total
                FROM (
                    WITH RECURSIVE month_range AS (
                        SELECT DATE_FORMAT(CURDATE() - INTERVAL {duration-1} DAY, '%Y-%m-01') AS month_start
                        UNION ALL SELECT DATE_FORMAT(month_start + INTERVAL 1 MONTH, '%Y-%m-01') FROM month_range
                        WHERE month_start < DATE_FORMAT(CURDATE(), '%Y-%m-01')
                    ) SELECT month_start FROM month_range
                ) AS m
                LEFT JOIN (
                    SELECT session_id, DATE(start_time) AS dt FROM t_user_kirocli_chat_history
                    UNION ALL
                    SELECT session_id, DATE(open_time) AS dt FROM t_user_kirocli_agent_log
                ) t ON t.dt >= m.month_start AND t.dt < DATE_FORMAT(m.month_start + INTERVAL 1 MONTH, '%Y-%m-01')
                GROUP BY m.month_start ORDER BY m.month_start;
                '''
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_kiroVisitorCountTrend] Query failed: {res.error.get('message', 'Unknown error')}")
            time_array = [str(r['time_start']) for r in res.data]
            count_array = [int(r['count_total']) for r in res.data]
            return {"series": [{"name": "Visitor", "group": "a", "values": count_array}], "common": time_array}
        except Exception as e:
            log.error(f"[get_kiroVisitorCountTrend] System error: {str(e)}")
            return {"series": [], "common": []}

    def get_kiroAgentQuestionWeek(self):
        try:
            sql = """
                SELECT a.agent,
                    COALESCE(SUM(CASE WHEN DATE(h.start_time) = CURDATE() THEN 1 ELSE 0 END), 0) AS today,
                    COALESCE(SUM(CASE WHEN DATE(h.start_time) = DATE_SUB(CURDATE(), INTERVAL 1 DAY) THEN 1 ELSE 0 END), 0) AS yesterday,
                    COALESCE(SUM(CASE WHEN DATE(h.start_time) = DATE_SUB(CURDATE(), INTERVAL 2 DAY) THEN 1 ELSE 0 END), 0) AS twoDaysAgo,
                    COALESCE(SUM(CASE WHEN DATE(h.start_time) = DATE_SUB(CURDATE(), INTERVAL 3 DAY) THEN 1 ELSE 0 END), 0) AS threeDaysAgo,
                    COALESCE(SUM(CASE WHEN DATE(h.start_time) = DATE_SUB(CURDATE(), INTERVAL 4 DAY) THEN 1 ELSE 0 END), 0) AS fourDaysAgo,
                    COALESCE(SUM(CASE WHEN DATE(h.start_time) = DATE_SUB(CURDATE(), INTERVAL 5 DAY) THEN 1 ELSE 0 END), 0) AS fiveDaysAgo,
                    COALESCE(SUM(CASE WHEN DATE(h.start_time) = DATE_SUB(CURDATE(), INTERVAL 6 DAY) THEN 1 ELSE 0 END), 0) AS sixDaysAgo,
                    COALESCE(SUM(CASE WHEN DATE(h.start_time) >= DATE_SUB(CURDATE(), INTERVAL 6 DAY) THEN 1 ELSE 0 END), 0) AS week
                FROM (SELECT DISTINCT agent FROM t_user_kirocli_chat_history) a
                LEFT JOIN t_user_kirocli_chat_history h
                    ON a.agent = h.agent AND DATE(h.start_time) >= DATE_SUB(CURDATE(), INTERVAL 6 DAY)
                GROUP BY a.agent;
            """
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_kiroAgentQuestionWeek] Query failed: {res.error.get('message', 'Unknown error')}")
            result = []
            for row in res.data:
                result.append({
                    "agent": row['agent'],
                    "today": int(row['today'] or 0),
                    "yesterday": int(row['yesterday'] or 0),
                    "twoDaysAgo": int(row['twoDaysAgo'] or 0),
                    "threeDaysAgo": int(row['threeDaysAgo'] or 0),
                    "fourDaysAgo": int(row['fourDaysAgo'] or 0),
                    "fiveDaysAgo": int(row['fiveDaysAgo'] or 0),
                    "sixDaysAgo": int(row['sixDaysAgo'] or 0),
                    "week": int(row['week'] or 0),
                })
            return result
        except Exception as e:
            log.error(f"[get_kiroAgentQuestionWeek] System error: {str(e)}")
            return []

    def get_kiroAgentSessionWeek(self):
        try:
            sql = """
                SELECT a.agent,
                    COALESCE(COUNT(DISTINCT CASE WHEN DATE(h.start_time) = CURDATE() THEN h.session_id END), 0) AS today,
                    COALESCE(COUNT(DISTINCT CASE WHEN DATE(h.start_time) = DATE_SUB(CURDATE(), INTERVAL 1 DAY) THEN h.session_id END), 0) AS yesterday,
                    COALESCE(COUNT(DISTINCT CASE WHEN DATE(h.start_time) = DATE_SUB(CURDATE(), INTERVAL 2 DAY) THEN h.session_id END), 0) AS twoDaysAgo,
                    COALESCE(COUNT(DISTINCT CASE WHEN DATE(h.start_time) = DATE_SUB(CURDATE(), INTERVAL 3 DAY) THEN h.session_id END), 0) AS threeDaysAgo,
                    COALESCE(COUNT(DISTINCT CASE WHEN DATE(h.start_time) = DATE_SUB(CURDATE(), INTERVAL 4 DAY) THEN h.session_id END), 0) AS fourDaysAgo,
                    COALESCE(COUNT(DISTINCT CASE WHEN DATE(h.start_time) = DATE_SUB(CURDATE(), INTERVAL 5 DAY) THEN h.session_id END), 0) AS fiveDaysAgo,
                    COALESCE(COUNT(DISTINCT CASE WHEN DATE(h.start_time) = DATE_SUB(CURDATE(), INTERVAL 6 DAY) THEN h.session_id END), 0) AS sixDaysAgo,
                    COALESCE(COUNT(DISTINCT CASE WHEN DATE(h.start_time) >= DATE_SUB(CURDATE(), INTERVAL 6 DAY) THEN h.session_id END), 0) AS week
                FROM (SELECT DISTINCT agent FROM t_user_kirocli_chat_history) a
                LEFT JOIN t_user_kirocli_chat_history h
                    ON a.agent = h.agent AND DATE(h.start_time) >= DATE_SUB(CURDATE(), INTERVAL 6 DAY)
                GROUP BY a.agent;
            """
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_kiroAgentSessionWeek] Query failed: {res.error.get('message', 'Unknown error')}")
            result = []
            for row in res.data:
                result.append({"agent": row['agent'], "today": int(row['today'] or 0), "yesterday": int(row['yesterday'] or 0), "twoDaysAgo": int(row['twoDaysAgo'] or 0), "threeDaysAgo": int(row['threeDaysAgo'] or 0), "fourDaysAgo": int(row['fourDaysAgo'] or 0), "fiveDaysAgo": int(row['fiveDaysAgo'] or 0), "sixDaysAgo": int(row['sixDaysAgo'] or 0), "week": int(row['week'] or 0)})
            return result
        except Exception as e:
            log.error(f"[get_kiroAgentSessionWeek] System error: {str(e)}")
            return []

    def get_kiroAgentVisitorWeek(self):
        try:
            sql = """
                SELECT a.agent,
                    COALESCE(COUNT(DISTINCT CASE WHEN DATE(h.dt) = CURDATE() THEN h.session_id END), 0) AS today,
                    COALESCE(COUNT(DISTINCT CASE WHEN DATE(h.dt) = DATE_SUB(CURDATE(), INTERVAL 1 DAY) THEN h.session_id END), 0) AS yesterday,
                    COALESCE(COUNT(DISTINCT CASE WHEN DATE(h.dt) = DATE_SUB(CURDATE(), INTERVAL 2 DAY) THEN h.session_id END), 0) AS twoDaysAgo,
                    COALESCE(COUNT(DISTINCT CASE WHEN DATE(h.dt) = DATE_SUB(CURDATE(), INTERVAL 3 DAY) THEN h.session_id END), 0) AS threeDaysAgo,
                    COALESCE(COUNT(DISTINCT CASE WHEN DATE(h.dt) = DATE_SUB(CURDATE(), INTERVAL 4 DAY) THEN h.session_id END), 0) AS fourDaysAgo,
                    COALESCE(COUNT(DISTINCT CASE WHEN DATE(h.dt) = DATE_SUB(CURDATE(), INTERVAL 5 DAY) THEN h.session_id END), 0) AS fiveDaysAgo,
                    COALESCE(COUNT(DISTINCT CASE WHEN DATE(h.dt) = DATE_SUB(CURDATE(), INTERVAL 6 DAY) THEN h.session_id END), 0) AS sixDaysAgo,
                    COALESCE(COUNT(DISTINCT CASE WHEN DATE(h.dt) >= DATE_SUB(CURDATE(), INTERVAL 6 DAY) THEN h.session_id END), 0) AS week
                FROM (
                    SELECT DISTINCT agent FROM t_user_kirocli_chat_history
                    UNION
                    SELECT DISTINCT agent FROM t_user_kirocli_agent_log
                ) a
                LEFT JOIN (
                    SELECT agent, session_id, DATE(start_time) AS dt FROM t_user_kirocli_chat_history WHERE DATE(start_time) >= DATE_SUB(CURDATE(), INTERVAL 6 DAY)
                    UNION ALL
                    SELECT agent, session_id, DATE(open_time) AS dt FROM t_user_kirocli_agent_log WHERE DATE(open_time) >= DATE_SUB(CURDATE(), INTERVAL 6 DAY)
                ) h ON a.agent = h.agent
                GROUP BY a.agent;
            """
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_kiroAgentVisitorWeek] Query failed: {res.error.get('message', 'Unknown error')}")
            result = []
            for row in res.data:
                result.append({"agent": row['agent'], "today": int(row['today'] or 0), "yesterday": int(row['yesterday'] or 0), "twoDaysAgo": int(row['twoDaysAgo'] or 0), "threeDaysAgo": int(row['threeDaysAgo'] or 0), "fourDaysAgo": int(row['fourDaysAgo'] or 0), "fiveDaysAgo": int(row['fiveDaysAgo'] or 0), "sixDaysAgo": int(row['sixDaysAgo'] or 0), "week": int(row['week'] or 0)})
            return result
        except Exception as e:
            log.error(f"[get_kiroAgentVisitorWeek] System error: {str(e)}")
            return []

    def get_kiroAgentUserWeek(self):
        try:
            sql = """
                SELECT a.agent,
                    COALESCE(COUNT(DISTINCT CASE WHEN DATE(h.dt) = CURDATE() THEN h.user END), 0) AS today,
                    COALESCE(COUNT(DISTINCT CASE WHEN DATE(h.dt) = DATE_SUB(CURDATE(), INTERVAL 1 DAY) THEN h.user END), 0) AS yesterday,
                    COALESCE(COUNT(DISTINCT CASE WHEN DATE(h.dt) = DATE_SUB(CURDATE(), INTERVAL 2 DAY) THEN h.user END), 0) AS twoDaysAgo,
                    COALESCE(COUNT(DISTINCT CASE WHEN DATE(h.dt) = DATE_SUB(CURDATE(), INTERVAL 3 DAY) THEN h.user END), 0) AS threeDaysAgo,
                    COALESCE(COUNT(DISTINCT CASE WHEN DATE(h.dt) = DATE_SUB(CURDATE(), INTERVAL 4 DAY) THEN h.user END), 0) AS fourDaysAgo,
                    COALESCE(COUNT(DISTINCT CASE WHEN DATE(h.dt) = DATE_SUB(CURDATE(), INTERVAL 5 DAY) THEN h.user END), 0) AS fiveDaysAgo,
                    COALESCE(COUNT(DISTINCT CASE WHEN DATE(h.dt) = DATE_SUB(CURDATE(), INTERVAL 6 DAY) THEN h.user END), 0) AS sixDaysAgo,
                    COALESCE(COUNT(DISTINCT CASE WHEN DATE(h.dt) >= DATE_SUB(CURDATE(), INTERVAL 6 DAY) THEN h.user END), 0) AS week
                FROM (
                    SELECT DISTINCT agent FROM t_user_kirocli_chat_history
                    UNION
                    SELECT DISTINCT agent FROM t_user_kirocli_agent_log
                ) a
                LEFT JOIN (
                    SELECT agent, user, DATE(start_time) AS dt FROM t_user_kirocli_chat_history WHERE DATE(start_time) >= DATE_SUB(CURDATE(), INTERVAL 6 DAY)
                    UNION ALL
                    SELECT agent, user, DATE(open_time) AS dt FROM t_user_kirocli_agent_log WHERE DATE(open_time) >= DATE_SUB(CURDATE(), INTERVAL 6 DAY)
                ) h ON a.agent = h.agent
                GROUP BY a.agent;
            """
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_kiroAgentUserWeek] Query failed: {res.error.get('message', 'Unknown error')}")
            result = []
            for row in res.data:
                result.append({"agent": row['agent'], "today": int(row['today'] or 0), "yesterday": int(row['yesterday'] or 0), "twoDaysAgo": int(row['twoDaysAgo'] or 0), "threeDaysAgo": int(row['threeDaysAgo'] or 0), "fourDaysAgo": int(row['fourDaysAgo'] or 0), "fiveDaysAgo": int(row['fiveDaysAgo'] or 0), "sixDaysAgo": int(row['sixDaysAgo'] or 0), "week": int(row['week'] or 0)})
            return result
        except Exception as e:
            log.error(f"[get_kiroAgentUserWeek] System error: {str(e)}")
            return []

    def get_kiroAgentQuestionTrend(self, duration):
        try:
            sql = f"""
                SELECT DISTINCT agent FROM t_user_kirocli_chat_history
                WHERE start_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY);
            """
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_kiroAgentQuestionTrend] Query failed: {res.error.get('message', 'Unknown error')}")
            kiro_agents = [r['agent'] for r in res.data]

            series = []
            common_time = None
            for agent in kiro_agents:
                if duration in (1, 7, 30):
                    sql2 = f'''
                    SELECT d.date AS time_start, CAST(COALESCE(COUNT(t.id), 0) AS UNSIGNED) AS question_count
                    FROM (
                        WITH RECURSIVE date_range AS (
                            SELECT CURDATE() - INTERVAL {duration-1} DAY AS date
                            UNION ALL SELECT date + INTERVAL 1 DAY FROM date_range WHERE date < CURDATE()
                        ) SELECT date FROM date_range
                    ) AS d
                    LEFT JOIN t_user_kirocli_chat_history t ON DATE(t.start_time) = d.date AND t.agent = '{agent}'
                    GROUP BY d.date ORDER BY d.date;
                    '''
                elif duration in (90, 180, 360):
                    sql2 = f'''
                    SELECT DATE_FORMAT(w.week_start, '%Y-%m-%d') AS time_start, CAST(COALESCE(COUNT(t.id), 0) AS UNSIGNED) AS question_count
                    FROM (
                        WITH RECURSIVE week_range AS (
                            SELECT DATE(CURDATE() - INTERVAL {duration-1} DAY - INTERVAL WEEKDAY(CURDATE() - INTERVAL {duration-1} DAY) DAY) AS week_start
                            UNION ALL SELECT week_start + INTERVAL 1 WEEK FROM week_range
                            WHERE week_start + INTERVAL 1 WEEK < CURDATE() - INTERVAL WEEKDAY(CURDATE()) DAY
                        ) SELECT week_start FROM week_range
                    ) AS w
                    LEFT JOIN t_user_kirocli_chat_history t
                        ON DATE(t.start_time) >= w.week_start AND DATE(t.start_time) < w.week_start + INTERVAL 1 WEEK AND t.agent = '{agent}'
                    GROUP BY w.week_start ORDER BY w.week_start;
                    '''
                else:
                    sql2 = f'''
                    SELECT m.month_start AS time_start, CAST(COALESCE(COUNT(t.id), 0) AS UNSIGNED) AS question_count
                    FROM (
                        WITH RECURSIVE month_range AS (
                            SELECT DATE_FORMAT(CURDATE() - INTERVAL {duration-1} DAY, '%Y-%m-01') AS month_start
                            UNION ALL SELECT DATE_FORMAT(month_start + INTERVAL 1 MONTH, '%Y-%m-01') FROM month_range
                            WHERE month_start < DATE_FORMAT(CURDATE(), '%Y-%m-01')
                        ) SELECT month_start FROM month_range
                    ) AS m
                    LEFT JOIN t_user_kirocli_chat_history t
                        ON DATE(t.start_time) >= m.month_start AND DATE(t.start_time) < DATE_FORMAT(m.month_start + INTERVAL 1 MONTH, '%Y-%m-01') AND t.agent = '{agent}'
                    GROUP BY m.month_start ORDER BY m.month_start;
                    '''
                res2 = self.primary_db_manager.execute_query(sql2)
                if not res2.success:
                    continue
                time_array = [str(r['time_start']) for r in res2.data]
                count_array = [int(r['question_count']) for r in res2.data]
                if common_time is None:
                    common_time = time_array
                processed_agent = re.sub(r' agent$', '', agent, flags=re.IGNORECASE)
                series.append({"name": processed_agent, "group": "a", "values": count_array})

            return {"series": series, "common": common_time if common_time else []}
        except Exception as e:
            log.error(f"[get_kiroAgentQuestionTrend] System error: {str(e)}")
            return {"series": [], "common": []}

    def get_skillUserCount(self, duration):
        try:
            sql = f"SELECT COUNT(DISTINCT user) AS cnt FROM t_user_kirocli_skill_log WHERE open_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY);"
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_skillUserCount] Query failed: {res.error.get('message', 'Unknown error')}")
            return int(res.data[0]['cnt'])
        except Exception as e:
            log.error(f"[get_skillUserCount] System error: {str(e)}")
            return 0

    def get_skillCount(self, duration):
        try:
            sql = f"SELECT COUNT(DISTINCT skill) AS cnt FROM t_user_kirocli_skill_log WHERE open_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY);"
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_skillCount] Query failed: {res.error.get('message', 'Unknown error')}")
            return int(res.data[0]['cnt'])
        except Exception as e:
            log.error(f"[get_skillCount] System error: {str(e)}")
            return 0

    def get_skillSessionCount(self, duration):
        try:
            sql = f"SELECT COUNT(DISTINCT session_id) AS cnt FROM t_user_kirocli_skill_log WHERE open_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY);"
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_skillSessionCount] Query failed: {res.error.get('message', 'Unknown error')}")
            return int(res.data[0]['cnt'])
        except Exception as e:
            log.error(f"[get_skillSessionCount] System error: {str(e)}")
            return 0

    def get_skillInvocationCount(self, duration):
        try:
            sql = f"SELECT COUNT(*) AS cnt FROM t_user_kirocli_skill_log WHERE open_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY);"
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_skillInvocationCount] Query failed: {res.error.get('message', 'Unknown error')}")
            return int(res.data[0]['cnt'])
        except Exception as e:
            log.error(f"[get_skillInvocationCount] System error: {str(e)}")
            return 0

    def get_skillUserRank(self, duration):
        try:
            sql = f"""
                SELECT skill, COUNT(DISTINCT user) AS cnt
                FROM t_user_kirocli_skill_log
                WHERE open_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                GROUP BY skill ORDER BY cnt DESC;
            """
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_skillUserRank] Query failed: {res.error.get('message', 'Unknown error')}")
            skills = [r['skill'] for r in res.data]
            values = [int(r['cnt']) for r in res.data]
            return {"common": skills, "series": [{"name": "Users", "values": values}]}
        except Exception as e:
            log.error(f"[get_skillUserRank] System error: {str(e)}")
            return {"common": [], "series": []}

    def get_skillInvocationRank(self, duration):
        try:
            sql = f"""
                SELECT skill, COUNT(*) AS cnt
                FROM t_user_kirocli_skill_log
                WHERE open_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                GROUP BY skill ORDER BY cnt DESC;
            """
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_skillInvocationRank] Query failed: {res.error.get('message', 'Unknown error')}")
            skills = [r['skill'] for r in res.data]
            values = [int(r['cnt']) for r in res.data]
            return {"common": skills, "series": [{"name": "Invocations", "values": values}]}
        except Exception as e:
            log.error(f"[get_skillInvocationRank] System error: {str(e)}")
            return {"common": [], "series": []}

    def get_skillInvocationWeek(self):
        try:
            sql = """
                SELECT a.skill,
                    COALESCE(SUM(CASE WHEN DATE(h.open_time) = CURDATE() THEN 1 ELSE 0 END), 0) AS today,
                    COALESCE(SUM(CASE WHEN DATE(h.open_time) = DATE_SUB(CURDATE(), INTERVAL 1 DAY) THEN 1 ELSE 0 END), 0) AS yesterday,
                    COALESCE(SUM(CASE WHEN DATE(h.open_time) = DATE_SUB(CURDATE(), INTERVAL 2 DAY) THEN 1 ELSE 0 END), 0) AS twoDaysAgo,
                    COALESCE(SUM(CASE WHEN DATE(h.open_time) = DATE_SUB(CURDATE(), INTERVAL 3 DAY) THEN 1 ELSE 0 END), 0) AS threeDaysAgo,
                    COALESCE(SUM(CASE WHEN DATE(h.open_time) = DATE_SUB(CURDATE(), INTERVAL 4 DAY) THEN 1 ELSE 0 END), 0) AS fourDaysAgo,
                    COALESCE(SUM(CASE WHEN DATE(h.open_time) = DATE_SUB(CURDATE(), INTERVAL 5 DAY) THEN 1 ELSE 0 END), 0) AS fiveDaysAgo,
                    COALESCE(SUM(CASE WHEN DATE(h.open_time) = DATE_SUB(CURDATE(), INTERVAL 6 DAY) THEN 1 ELSE 0 END), 0) AS sixDaysAgo,
                    COALESCE(SUM(CASE WHEN DATE(h.open_time) >= DATE_SUB(CURDATE(), INTERVAL 6 DAY) THEN 1 ELSE 0 END), 0) AS week
                FROM (SELECT DISTINCT skill FROM t_user_kirocli_skill_log) a
                LEFT JOIN t_user_kirocli_skill_log h
                    ON a.skill = h.skill AND DATE(h.open_time) >= DATE_SUB(CURDATE(), INTERVAL 6 DAY)
                GROUP BY a.skill;
            """
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_skillInvocationWeek] Query failed: {res.error.get('message', 'Unknown error')}")
            result = []
            for row in res.data:
                result.append({
                    "agent": row['skill'],
                    "today": int(row['today'] or 0),
                    "yesterday": int(row['yesterday'] or 0),
                    "twoDaysAgo": int(row['twoDaysAgo'] or 0),
                    "threeDaysAgo": int(row['threeDaysAgo'] or 0),
                    "fourDaysAgo": int(row['fourDaysAgo'] or 0),
                    "fiveDaysAgo": int(row['fiveDaysAgo'] or 0),
                    "sixDaysAgo": int(row['sixDaysAgo'] or 0),
                    "week": int(row['week'] or 0),
                })
            return result
        except Exception as e:
            log.error(f"[get_skillInvocationWeek] System error: {str(e)}")
            return []

    def get_questionCount(self, duration):
        try:
            sql = f"""
                SELECT
                    COUNT(*) AS non_null_total_count
                FROM t_session_chat_history
                WHERE
                    create_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                    AND question_context IS NOT NULL
                    AND question_context != '';
            """
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(
                    f"[get_questionCount] Query failed: {res.error.get('message', 'Unknown error')}")

            try:
                resp = int(res.data[0]['non_null_total_count'])
                return resp
            except (KeyError, IndexError, ValueError) as e:
                log.error(
                    f"[get_questionCount] Error parsing result: {str(e)}")
                return 0

        except Exception as e:
            log.error(f"[get_questionCount] System error: {str(e)}")
            return 0

    def get_sessionCount(self, duration):
        try:
            sql = f"""
                SELECT
                    COUNT(DISTINCT id) AS distinct_id_count
                FROM t_session
                WHERE
                    create_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                    AND status = 1;
            """
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(
                    f"[get_sessionCount] Query failed: {res.error.get('message', 'Unknown error')}")

            try:
                resp = int(res.data[0]['distinct_id_count'])
                return resp
            except (KeyError, IndexError, ValueError) as e:
                log.error(f"[get_sessionCount] Error parsing result: {str(e)}")
                return 0

        except Exception as e:
            log.error(f"[get_sessionCount] System error: {str(e)}")
            return 0

    def get_sessionQuestionCount(self, duration):
        try:
            sql = f"""
                SELECT
                    COUNT(DISTINCT session_id) AS distinct_valid_session_count
                FROM t_session_chat_history
                WHERE
                    create_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                    AND question_context IS NOT NULL
                    AND question_context != '';
            """
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(
                    f"[get_sessionQuestionCount] Query failed: {res.error.get('message', 'Unknown error')}")

            try:
                resp = int(res.data[0]['distinct_valid_session_count'])
                return resp
            except (KeyError, IndexError, ValueError) as e:
                log.error(
                    f"[get_sessionQuestionCount] Error parsing result: {str(e)}")
                return 0

        except Exception as e:
            log.error(f"[get_sessionQuestionCount] System error: {str(e)}")
            return 0

    def get_agentQuestionCount(self, duration):
        try:
            agent_list = []
            agent_question_count = []

            for agent in self.agent_list:
                try:
                    sql = f"""
                        SELECT
                            COUNT(*) AS agent_valid_question_count
                        FROM t_session_chat_history
                        WHERE
                            create_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                            AND agent IS NOT NULL
                            AND agent = "{agent}"
                            AND question_context IS NOT NULL
                            AND question_context != '';
                    """
                    res = self.primary_db_manager.execute_query(sql)
                    if not res.success:
                        raise RuntimeError(
                            f"[get_agentQuestionCount] Query failed for agent {agent}: {res.error.get('message', 'Unknown error')}")

                    agent_list.append(agent)

                    question_count = res.data[0]['agent_valid_question_count'] if res.data else None
                    agent_question_count.append(
                        question_count if question_count is not None else 0)

                except Exception as e:
                    log.error(
                        f"[get_agentQuestionCount] Error processing agent {agent}: {str(e)}")
                    continue

            resp = {
                "common": agent_list,
                "series": [{"name": "Questions", "values": agent_question_count}]
            }
            return resp

        except Exception as e:
            log.error(f"[get_agentQuestionCount] System error: {str(e)}")
            return {"common": [], "series": []}

    def get_agentUserCount(self, duration):
        try:
            agent_list = []
            agent_user_count = []

            for agent in self.agent_list:
                try:
                    sql = f"""
                        SELECT
                            COUNT(DISTINCT eid) AS agent_user_count
                        FROM t_session_chat_history
                        WHERE
                            create_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                            AND agent IS NOT NULL
                            AND agent = "{agent}"
                            AND question_context IS NOT NULL
                            AND question_context != '';
                    """
                    res = self.primary_db_manager.execute_query(sql)
                    if not res.success:
                        raise RuntimeError(
                            f"[get_agentUserCount] Query failed for agent {agent}: {res.error.get('message', 'Unknown error')}")

                    agent_list.append(agent)
                    user_count = res.data[0]['agent_user_count'] if res.data else 0
                    agent_user_count.append(user_count if user_count is not None else 0)

                except Exception as e:
                    log.error(f"[get_agentUserCount] Error processing agent {agent}: {str(e)}")
                    continue

            return {
                "common": agent_list,
                "series": [{"name": "Users", "values": agent_user_count}]
            }

        except Exception as e:
            log.error(f"[get_agentUserCount] System error: {str(e)}")
            return {"common": [], "series": []}

    def get_agentSessionCount(self, duration):
        try:
            agent_list = []
            agent_session_count = []

            for agent in self.agent_list:
                try:
                    sql = f"""
                        SELECT
                            COUNT(DISTINCT session_id) AS agent_session_count
                        FROM t_session_chat_history
                        WHERE
                            create_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                            AND agent IS NOT NULL
                            AND agent = "{agent}"
                            AND question_context IS NOT NULL
                            AND question_context != '';
                    """
                    res = self.primary_db_manager.execute_query(sql)
                    if not res.success:
                        raise RuntimeError(
                            f"[get_agentSessionCount] Query failed for agent {agent}: {res.error.get('message', 'Unknown error')}")

                    agent_list.append(agent)
                    session_count = res.data[0]['agent_session_count'] if res.data else 0
                    agent_session_count.append(session_count if session_count is not None else 0)

                except Exception as e:
                    log.error(f"[get_agentSessionCount] Error processing agent {agent}: {str(e)}")
                    continue

            return {
                "common": agent_list,
                "series": [{"name": "Sessions", "values": agent_session_count}]
            }

        except Exception as e:
            log.error(f"[get_agentSessionCount] System error: {str(e)}")
            return {"common": [], "series": []}

    def get_agentQuestionCountWeek(self):
        try:
            result = []

            for agent in self.agent_list:
                try:
                    sql = f"""
                        SELECT
                            SUM(CASE WHEN DATE(create_time) = CURDATE() THEN 1 ELSE 0 END) AS today,
                            SUM(CASE WHEN DATE(create_time) = DATE_SUB(CURDATE(), INTERVAL 1 DAY) THEN 1 ELSE 0 END) AS yesterday,
                            SUM(CASE WHEN DATE(create_time) = DATE_SUB(CURDATE(), INTERVAL 2 DAY) THEN 1 ELSE 0 END) AS twoDaysAgo,
                            SUM(CASE WHEN DATE(create_time) = DATE_SUB(CURDATE(), INTERVAL 3 DAY) THEN 1 ELSE 0 END) AS threeDaysAgo,
                            SUM(CASE WHEN DATE(create_time) = DATE_SUB(CURDATE(), INTERVAL 4 DAY) THEN 1 ELSE 0 END) AS fourDaysAgo,
                            SUM(CASE WHEN DATE(create_time) = DATE_SUB(CURDATE(), INTERVAL 5 DAY) THEN 1 ELSE 0 END) AS fiveDaysAgo,
                            SUM(CASE WHEN DATE(create_time) = DATE_SUB(CURDATE(), INTERVAL 6 DAY) THEN 1 ELSE 0 END) AS sixDaysAgo,
                            SUM(CASE WHEN DATE(create_time) >= DATE_SUB(CURDATE(), INTERVAL 6 DAY) THEN 1 ELSE 0 END) AS week
                        FROM t_session_chat_history
                        WHERE
                            agent = "{agent}"
                            AND question_context IS NOT NULL
                            AND question_context != ''
                            AND DATE(create_time) >= DATE_SUB(CURDATE(), INTERVAL 6 DAY);
                    """
                    res = self.primary_db_manager.execute_query(sql)
                    if not res.success:
                        raise RuntimeError(
                            f"[get_agentQuestionCountWeek] Query failed for agent {agent}: {res.error.get('message', 'Unknown error')}")

                    if res.data:
                        data = res.data[0]
                        result.append({
                            "agent": agent,
                            "today": int(data['today']) if data['today'] else 0,
                            "yesterday": int(data['yesterday']) if data['yesterday'] else 0,
                            "twoDaysAgo": int(data['twoDaysAgo']) if data['twoDaysAgo'] else 0,
                            "threeDaysAgo": int(data['threeDaysAgo']) if data['threeDaysAgo'] else 0,
                            "fourDaysAgo": int(data['fourDaysAgo']) if data['fourDaysAgo'] else 0,
                            "fiveDaysAgo": int(data['fiveDaysAgo']) if data['fiveDaysAgo'] else 0,
                            "sixDaysAgo": int(data['sixDaysAgo']) if data['sixDaysAgo'] else 0,
                            "week": int(data['week']) if data['week'] else 0
                        })

                except Exception as e:
                    log.error(
                        f"[get_agentQuestionCountWeek] Error processing agent {agent}: {str(e)}")
                    continue

            return result

        except Exception as e:
            log.error(f"[get_agentQuestionCountWeek] System error: {str(e)}")
            return []

    def get_agentSessionCountWeek(self):
        try:
            result = []
            for agent in self.agent_list:
                try:
                    sql = f"""
                        SELECT
                            COUNT(DISTINCT CASE WHEN DATE(create_time) = CURDATE() THEN session_id END) AS today,
                            COUNT(DISTINCT CASE WHEN DATE(create_time) = DATE_SUB(CURDATE(), INTERVAL 1 DAY) THEN session_id END) AS yesterday,
                            COUNT(DISTINCT CASE WHEN DATE(create_time) = DATE_SUB(CURDATE(), INTERVAL 2 DAY) THEN session_id END) AS twoDaysAgo,
                            COUNT(DISTINCT CASE WHEN DATE(create_time) = DATE_SUB(CURDATE(), INTERVAL 3 DAY) THEN session_id END) AS threeDaysAgo,
                            COUNT(DISTINCT CASE WHEN DATE(create_time) = DATE_SUB(CURDATE(), INTERVAL 4 DAY) THEN session_id END) AS fourDaysAgo,
                            COUNT(DISTINCT CASE WHEN DATE(create_time) = DATE_SUB(CURDATE(), INTERVAL 5 DAY) THEN session_id END) AS fiveDaysAgo,
                            COUNT(DISTINCT CASE WHEN DATE(create_time) = DATE_SUB(CURDATE(), INTERVAL 6 DAY) THEN session_id END) AS sixDaysAgo,
                            COUNT(DISTINCT CASE WHEN DATE(create_time) >= DATE_SUB(CURDATE(), INTERVAL 6 DAY) THEN session_id END) AS week
                        FROM t_session_chat_history
                        WHERE agent = "{agent}" AND question_context IS NOT NULL AND question_context != ''
                            AND DATE(create_time) >= DATE_SUB(CURDATE(), INTERVAL 6 DAY);
                    """
                    res = self.primary_db_manager.execute_query(sql)
                    if not res.success:
                        continue
                    if res.data:
                        data = res.data[0]
                        result.append({"agent": agent, "today": int(data['today'] or 0), "yesterday": int(data['yesterday'] or 0), "twoDaysAgo": int(data['twoDaysAgo'] or 0), "threeDaysAgo": int(data['threeDaysAgo'] or 0), "fourDaysAgo": int(data['fourDaysAgo'] or 0), "fiveDaysAgo": int(data['fiveDaysAgo'] or 0), "sixDaysAgo": int(data['sixDaysAgo'] or 0), "week": int(data['week'] or 0)})
                except Exception as e:
                    log.error(f"[get_agentSessionCountWeek] Error for agent {agent}: {str(e)}")
                    continue
            return result
        except Exception as e:
            log.error(f"[get_agentSessionCountWeek] System error: {str(e)}")
            return []

    def get_agentUserCountWeek(self):
        try:
            result = []
            for agent in self.agent_list:
                try:
                    sql = f"""
                        SELECT
                            COUNT(DISTINCT CASE WHEN DATE(create_time) = CURDATE() THEN eid END) AS today,
                            COUNT(DISTINCT CASE WHEN DATE(create_time) = DATE_SUB(CURDATE(), INTERVAL 1 DAY) THEN eid END) AS yesterday,
                            COUNT(DISTINCT CASE WHEN DATE(create_time) = DATE_SUB(CURDATE(), INTERVAL 2 DAY) THEN eid END) AS twoDaysAgo,
                            COUNT(DISTINCT CASE WHEN DATE(create_time) = DATE_SUB(CURDATE(), INTERVAL 3 DAY) THEN eid END) AS threeDaysAgo,
                            COUNT(DISTINCT CASE WHEN DATE(create_time) = DATE_SUB(CURDATE(), INTERVAL 4 DAY) THEN eid END) AS fourDaysAgo,
                            COUNT(DISTINCT CASE WHEN DATE(create_time) = DATE_SUB(CURDATE(), INTERVAL 5 DAY) THEN eid END) AS fiveDaysAgo,
                            COUNT(DISTINCT CASE WHEN DATE(create_time) = DATE_SUB(CURDATE(), INTERVAL 6 DAY) THEN eid END) AS sixDaysAgo,
                            COUNT(DISTINCT CASE WHEN DATE(create_time) >= DATE_SUB(CURDATE(), INTERVAL 6 DAY) THEN eid END) AS week
                        FROM t_session_chat_history
                        WHERE agent = "{agent}" AND question_context IS NOT NULL AND question_context != ''
                            AND DATE(create_time) >= DATE_SUB(CURDATE(), INTERVAL 6 DAY);
                    """
                    res = self.primary_db_manager.execute_query(sql)
                    if not res.success:
                        continue
                    if res.data:
                        data = res.data[0]
                        result.append({"agent": agent, "today": int(data['today'] or 0), "yesterday": int(data['yesterday'] or 0), "twoDaysAgo": int(data['twoDaysAgo'] or 0), "threeDaysAgo": int(data['threeDaysAgo'] or 0), "fourDaysAgo": int(data['fourDaysAgo'] or 0), "fiveDaysAgo": int(data['fiveDaysAgo'] or 0), "sixDaysAgo": int(data['sixDaysAgo'] or 0), "week": int(data['week'] or 0)})
                except Exception as e:
                    log.error(f"[get_agentUserCountWeek] Error for agent {agent}: {str(e)}")
                    continue
            return result
        except Exception as e:
            log.error(f"[get_agentUserCountWeek] System error: {str(e)}")
            return []

    def get_sessionCountTrend(self, duration):
        try:
            time_array = []
            count_array = []

            if duration in (1, 7, 30):
                sql = f'''
                SELECT
                    date_range.date AS time_start,
                    CAST(COALESCE(COUNT(t.id), 0) AS UNSIGNED) AS count_total
                FROM (
                    WITH RECURSIVE date_range AS (
                        SELECT CURDATE() - INTERVAL {duration-1} DAY AS date
                        UNION ALL
                        SELECT date + INTERVAL 1 DAY FROM date_range
                        WHERE date < CURDATE()
                    )
                    SELECT date FROM date_range
                ) AS date_range
                LEFT JOIN t_session t
                    ON DATE(t.create_time) = date_range.date
                GROUP BY date_range.date
                ORDER BY date_range.date;
                '''
            elif duration in (90, 180, 360):
                sql = f'''
                SELECT
                    DATE_FORMAT(week_range.week_start, '%Y-%m-%d') AS time_start,
                    CAST(COALESCE(COUNT(t.id), 0) AS UNSIGNED) AS count_total
                FROM (
                    WITH RECURSIVE week_range AS (
                        SELECT DATE(CURDATE() - INTERVAL {duration-1} DAY - INTERVAL WEEKDAY(CURDATE() - INTERVAL {duration-1} DAY) DAY) AS week_start
                        UNION ALL
                        SELECT week_start + INTERVAL 1 WEEK
                        FROM week_range
                        WHERE week_start + INTERVAL 1 WEEK < CURDATE() - INTERVAL WEEKDAY(CURDATE()) DAY
                    )
                    SELECT week_start FROM week_range
                ) AS week_range
                LEFT JOIN t_session t
                    ON DATE(t.create_time) >= week_range.week_start
                    AND DATE(t.create_time) < week_range.week_start + INTERVAL 1 WEEK
                GROUP BY week_range.week_start
                ORDER BY week_range.week_start;
                '''
            elif duration == 1080:
                sql = f'''
                SELECT
                    month_range.month_start AS time_start,
                    CAST(COALESCE(COUNT(t.id), 0) AS UNSIGNED) AS count_total
                FROM (
                    WITH RECURSIVE month_range AS (
                        SELECT DATE_FORMAT(
                            CURDATE() - INTERVAL {duration-1} DAY,
                            '%Y-%m-01'
                        ) AS month_start
                        UNION ALL
                        SELECT DATE_FORMAT(
                            month_start + INTERVAL 1 MONTH,
                            '%Y-%m-01'
                        ) AS month_start
                        FROM month_range
                        WHERE month_start < DATE_FORMAT(
                            CURDATE(),
                            '%Y-%m-01'
                        )
                    )
                    SELECT month_start FROM month_range
                ) AS month_range
                LEFT JOIN t_session t
                    ON DATE(t.create_time) >= month_range.month_start
                    AND DATE(t.create_time) < DATE_FORMAT(
                        month_range.month_start + INTERVAL 1 MONTH,
                        '%Y-%m-01'
                    )
                GROUP BY month_range.month_start
                ORDER BY month_range.month_start;
                '''
            else:
                raise ValueError(
                    f"[get_sessionCountTrend] Not support duration: {duration}, Please check 30、90、180、360 or 1080")

            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(
                    f"[get_sessionCountTrend] Query failed: {res.error.get('message', 'Unknown error')}")

            try:
                for item in res.data:
                    time_str = item['time_start']
                    time_array.append(time_str)
                    count_array.append(int(item['count_total']))
            except (KeyError, ValueError) as e:
                log.error(
                    f"[get_sessionCountTrend] Data parsing error: {str(e)}")
                return {"series": [], "common": []}

            return {
                "series": [{
                    "name": "Session",
                    "group": "a",
                    "values": count_array
                }],
                "common": time_array
            }

        except Exception as e:
            log.error(f"[get_sessionCountTrend] System error: {str(e)}")
            return {"series": [], "common": []}

    def get_questionCountTrend(self, duration):
        try:
            time_array = []
            count_array = []
            agent_in = tuple(self.agent_list) if len(self.agent_list) > 1 else f"('{self.agent_list[0]}')" if self.agent_list else "('')"

            if duration in (1, 7, 30):
                sql = f'''
                SELECT
                    date_range.date AS time_start,
                    CAST(COALESCE(SUM(CASE WHEN t.question_context IS NOT NULL AND t.question_context != '' THEN 1 ELSE 0 END), 0) AS UNSIGNED) AS count_total,
                    CAST(COALESCE(SUM(CASE WHEN t.question_context IS NOT NULL AND t.question_context != '' AND t.agent IN {agent_in} THEN 1 ELSE 0 END), 0) AS UNSIGNED) AS agent_count
                FROM (
                    WITH RECURSIVE date_range AS (
                        SELECT CURDATE() - INTERVAL {duration-1} DAY AS date
                        UNION ALL
                        SELECT date + INTERVAL 1 DAY FROM date_range
                        WHERE date < CURDATE()
                    )
                    SELECT date FROM date_range
                ) AS date_range
                LEFT JOIN t_session_chat_history t
                    ON DATE(t.create_time) = date_range.date
                GROUP BY date_range.date
                ORDER BY date_range.date;
                '''
            elif duration in (90, 180, 360):
                sql = f'''
                SELECT
                    DATE_FORMAT(week_range.week_start, '%Y-%m-%d') AS time_start,
                    CAST(COALESCE(SUM(CASE WHEN t.question_context IS NOT NULL AND t.question_context != '' THEN 1 ELSE 0 END), 0) AS UNSIGNED) AS count_total,
                    CAST(COALESCE(SUM(CASE WHEN t.question_context IS NOT NULL AND t.question_context != '' AND t.agent IN {agent_in} THEN 1 ELSE 0 END), 0) AS UNSIGNED) AS agent_count
                FROM (
                    WITH RECURSIVE week_range AS (
                        SELECT DATE(CURDATE() - INTERVAL {duration-1} DAY - INTERVAL WEEKDAY(CURDATE() - INTERVAL {duration-1} DAY) DAY) AS week_start
                        UNION ALL
                        SELECT week_start + INTERVAL 1 WEEK
                        FROM week_range
                        WHERE week_start + INTERVAL 1 WEEK < CURDATE() - INTERVAL WEEKDAY(CURDATE()) DAY
                    )
                    SELECT week_start FROM week_range
                ) AS week_range
                LEFT JOIN t_session_chat_history t
                    ON DATE(t.create_time) >= week_range.week_start
                    AND DATE(t.create_time) < week_range.week_start + INTERVAL 1 WEEK
                GROUP BY week_range.week_start
                ORDER BY week_range.week_start;
                '''
            elif duration == 1080:
                sql = f'''
                SELECT
                    month_range.month_start AS time_start,
                    CAST(COALESCE(SUM(CASE WHEN t.question_context IS NOT NULL AND t.question_context != '' THEN 1 ELSE 0 END), 0) AS UNSIGNED) AS count_total,
                    CAST(COALESCE(SUM(CASE WHEN t.question_context IS NOT NULL AND t.question_context != '' AND t.agent IN {agent_in} THEN 1 ELSE 0 END), 0) AS UNSIGNED) AS agent_count
                FROM (
                    WITH RECURSIVE month_range AS (
                        SELECT DATE_FORMAT(
                            CURDATE() - INTERVAL {duration-1} DAY,
                            '%Y-%m-01'
                        ) AS month_start
                        UNION ALL
                        SELECT DATE_FORMAT(
                            month_start + INTERVAL 1 MONTH,
                            '%Y-%m-01'
                        ) AS month_start
                        FROM month_range
                        WHERE month_start < DATE_FORMAT(
                            CURDATE(),
                            '%Y-%m-01'
                        )
                    )
                    SELECT month_start FROM month_range
                ) AS month_range
                LEFT JOIN t_session_chat_history t
                    ON DATE(t.create_time) >= month_range.month_start
                    AND DATE(t.create_time) < DATE_FORMAT(
                        month_range.month_start + INTERVAL 1 MONTH,
                        '%Y-%m-01'
                    )
                GROUP BY month_range.month_start
                ORDER BY month_range.month_start;
                '''
            else:
                raise ValueError(
                    f"[get_questionCountTrend] Not support duration: {duration}, Please check 30、90、180、360 or 1080")

            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(
                    f"[get_questionCountTrend] Query failed: {res.error.get('message', 'Unknown error')}")

            try:
                agent_count_array = []
                non_agent_count_array = []
                for item in res.data:
                    time_str = item['time_start']
                    time_array.append(time_str)
                    count_array.append(int(item['count_total']))
                    agent_count_array.append(int(item['agent_count']))
                    non_agent_count_array.append(int(item['count_total']) - int(item['agent_count']))
            except (KeyError, ValueError) as e:
                log.error(
                    f"[get_questionCountTrend] Data parsing error: {str(e)}")
                return {"series": [], "common": []}

            return {
                "series": [
                    {"name": "Agent Questions", "group": "a", "values": agent_count_array},
                    {"name": "Non-Agent Questions", "group": "a", "values": non_agent_count_array}
                ],
                "common": time_array
            }

        except Exception as e:
            log.error(f"[get_questionCountTrend] System error: {str(e)}")
            return {"series": [], "common": []}

    def get_webUserCountTrend(self, duration):
        try:
            time_array = []
            count_array = []

            if duration in (1, 7, 30):
                sql = f'''
                SELECT date_range.date AS time_start,
                    CAST(COALESCE(COUNT(DISTINCT t.eid), 0) AS UNSIGNED) AS count_total
                FROM (
                    WITH RECURSIVE date_range AS (
                        SELECT CURDATE() - INTERVAL {duration-1} DAY AS date
                        UNION ALL SELECT date + INTERVAL 1 DAY FROM date_range WHERE date < CURDATE()
                    ) SELECT date FROM date_range
                ) AS date_range
                LEFT JOIN t_sys_user_login_log t ON DATE(t.login_time) = date_range.date
                GROUP BY date_range.date ORDER BY date_range.date;
                '''
            elif duration in (90, 180, 360):
                sql = f'''
                SELECT DATE_FORMAT(week_range.week_start, '%Y-%m-%d') AS time_start,
                    CAST(COALESCE(COUNT(DISTINCT t.eid), 0) AS UNSIGNED) AS count_total
                FROM (
                    WITH RECURSIVE week_range AS (
                        SELECT DATE(CURDATE() - INTERVAL {duration-1} DAY - INTERVAL WEEKDAY(CURDATE() - INTERVAL {duration-1} DAY) DAY) AS week_start
                        UNION ALL SELECT week_start + INTERVAL 1 WEEK FROM week_range
                        WHERE week_start + INTERVAL 1 WEEK < CURDATE() - INTERVAL WEEKDAY(CURDATE()) DAY
                    ) SELECT week_start FROM week_range
                ) AS week_range
                LEFT JOIN t_sys_user_login_log t
                    ON DATE(t.login_time) >= week_range.week_start AND DATE(t.login_time) < week_range.week_start + INTERVAL 1 WEEK
                GROUP BY week_range.week_start ORDER BY week_range.week_start;
                '''
            else:
                sql = f'''
                SELECT month_range.month_start AS time_start,
                    CAST(COALESCE(COUNT(DISTINCT t.eid), 0) AS UNSIGNED) AS count_total
                FROM (
                    WITH RECURSIVE month_range AS (
                        SELECT DATE_FORMAT(CURDATE() - INTERVAL {duration-1} DAY, '%Y-%m-01') AS month_start
                        UNION ALL SELECT DATE_FORMAT(month_start + INTERVAL 1 MONTH, '%Y-%m-01') FROM month_range
                        WHERE month_start < DATE_FORMAT(CURDATE(), '%Y-%m-01')
                    ) SELECT month_start FROM month_range
                ) AS month_range
                LEFT JOIN t_sys_user_login_log t
                    ON DATE(t.login_time) >= month_range.month_start
                    AND DATE(t.login_time) < DATE_FORMAT(month_range.month_start + INTERVAL 1 MONTH, '%Y-%m-01')
                GROUP BY month_range.month_start ORDER BY month_range.month_start;
                '''

            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_webUserCountTrend] Query failed: {res.error.get('message', 'Unknown error')}")
            for item in res.data:
                time_array.append(str(item['time_start']))
                count_array.append(int(item['count_total']))
            return {"series": [{"name": "User", "group": "a", "values": count_array}], "common": time_array}
        except Exception as e:
            log.error(f"[get_webUserCountTrend] System error: {str(e)}")
            return {"series": [], "common": []}

    def get_visitCountTrend(self, duration):
        try:
            time_array = []
            count_array = []

            if duration in (1, 7, 30):
                sql = f'''
                SELECT
                    date_range.date AS time_start,
                    CAST(COALESCE(COUNT(t.id), 0) AS UNSIGNED) AS count_total
                FROM (
                    WITH RECURSIVE date_range AS (
                        SELECT CURDATE() - INTERVAL {duration-1} DAY AS date
                        UNION ALL
                        SELECT date + INTERVAL 1 DAY FROM date_range
                        WHERE date < CURDATE()
                    )
                    SELECT date FROM date_range
                ) AS date_range
                LEFT JOIN t_sys_user_login_log t
                    ON DATE(t.login_time) = date_range.date
                GROUP BY date_range.date
                ORDER BY date_range.date;
                '''
            elif duration in (90, 180, 360):
                sql = f'''
                SELECT
                    DATE_FORMAT(week_range.week_start, '%Y-%m-%d') AS time_start,
                    CAST(COALESCE(COUNT(t.id), 0) AS UNSIGNED) AS count_total
                FROM (
                    WITH RECURSIVE week_range AS (
                        SELECT DATE(CURDATE() - INTERVAL {duration-1} DAY - INTERVAL WEEKDAY(CURDATE() - INTERVAL {duration-1} DAY) DAY) AS week_start
                        UNION ALL
                        SELECT week_start + INTERVAL 1 WEEK
                        FROM week_range
                        WHERE week_start + INTERVAL 1 WEEK < CURDATE() - INTERVAL WEEKDAY(CURDATE()) DAY
                    )
                    SELECT week_start FROM week_range
                ) AS week_range
                LEFT JOIN t_sys_user_login_log t
                    ON DATE(t.login_time) >= week_range.week_start
                    AND DATE(t.login_time) < week_range.week_start + INTERVAL 1 WEEK
                GROUP BY week_range.week_start
                ORDER BY week_range.week_start;
                '''
            elif duration == 1080:
                sql = f'''
                SELECT
                    month_range.month_start AS time_start,
                    CAST(COALESCE(COUNT(t.id), 0) AS UNSIGNED) AS count_total
                FROM (
                    WITH RECURSIVE month_range AS (
                        SELECT DATE_FORMAT(
                            CURDATE() - INTERVAL {duration-1} DAY,
                            '%Y-%m-01'
                        ) AS month_start
                        UNION ALL
                        SELECT DATE_FORMAT(
                            month_start + INTERVAL 1 MONTH,
                            '%Y-%m-01'
                        ) AS month_start
                        FROM month_range
                        WHERE month_start < DATE_FORMAT(
                            CURDATE(),
                            '%Y-%m-01'
                        )
                    )
                    SELECT month_start FROM month_range
                ) AS month_range
                LEFT JOIN t_sys_user_login_log t
                    ON DATE(t.login_time) >= month_range.month_start
                    AND DATE(t.login_time) < DATE_FORMAT(
                        month_range.month_start + INTERVAL 1 MONTH,
                        '%Y-%m-01'
                    )
                GROUP BY month_range.month_start
                ORDER BY month_range.month_start;
                '''
            else:
                raise ValueError(f"[get_visitCountTrend] Not support duration: {duration}")

            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(f"[get_visitCountTrend] Query failed: {res.error.get('message', 'Unknown error')}")

            for item in res.data:
                time_array.append(item['time_start'])
                count_array.append(int(item['count_total']))

            return {
                "series": [{"name": "Visitor", "group": "a", "values": count_array}],
                "common": time_array
            }

        except Exception as e:
            log.error(f"[get_visitCountTrend] System error: {str(e)}")
            return {"series": [], "common": []}

    @cost_time_without_pre_log
    def get_visit(self, req: ReqVo.FeedbackDuration):
        duration_map = {
            0: 30,
            1: 90,
            2: 180,
            3: 360,
            4: 1080,
            5: 1,
            6: 7
        }
        duration = duration_map.get(req.selectedDropdownValue, 1080)

        try:

            return {
                "visitCount": self.get_visitCount(duration),
                "webUserCount": self.get_webUserCount(duration),
                "questionCount": self.get_questionCount(duration),
                "sessionCount": self.get_sessionCount(duration),
                "sessionQuestionCount": self.get_sessionQuestionCount(duration),
                "questionForAgent": self.get_agentQuestionCount(duration),
                "userForAgent": self.get_agentUserCount(duration),
                "sessionForAgent": self.get_agentSessionCount(duration),
                "sessionCountTrend": self.get_sessionCountTrend(duration),
                "questionCountTrend": self.get_questionCountTrend(duration),
                "visitCountTrend": self.get_visitCountTrend(duration),
                "webUserCountTrend": self.get_webUserCountTrend(duration),
                "agentQuestionWeek": self.get_agentQuestionCountWeek(),
                "agentSessionWeek": self.get_agentSessionCountWeek(),
                "agentUserWeek": self.get_agentUserCountWeek(),                "kiroUserCount": self.get_kiroUserCount(duration),
                "kiroQuestionCount": self.get_kiroQuestionCount(duration),
                "kiroSessionCount": self.get_kiroSessionCount(duration),
                "kiroSessionQuestionCount": self.get_kiroSessionQuestionCount(duration),
                "kiroQuestionForAgent": self.get_kiroQuestionForAgent(duration),
                "kiroUserForAgent": self.get_kiroUserForAgent(duration),
                "kiroSessionForAgent": self.get_kiroSessionForAgent(duration),
                "kiroSessionChatOnlyForAgent": self.get_kiroSessionChatOnlyForAgent(duration),
                "kiroSessionCountTrend": self.get_kiroSessionCountTrend(duration),
                "kiroQuestionCountTrend": self.get_kiroQuestionCountTrend(duration),
                "kiroUserCountTrend": self.get_kiroUserCountTrend(duration),
                "kiroVisitorCountTrend": self.get_kiroVisitorCountTrend(duration),
                "kiroAgentQuestionWeek": self.get_kiroAgentQuestionWeek(),
                "kiroAgentSessionWeek": self.get_kiroAgentSessionWeek(),
                "kiroAgentVisitorWeek": self.get_kiroAgentVisitorWeek(),
                "kiroAgentUserWeek": self.get_kiroAgentUserWeek(),
                "kiroAgentQuestionTrend": self.get_kiroAgentQuestionTrend(duration),
                "agentQuestionTrend": self.get_agentQuestionTrend(duration),
                "skillUserCount": self.get_skillUserCount(duration),
                "skillCount": self.get_skillCount(duration),
                "skillSessionCount": self.get_skillSessionCount(duration),
                "skillInvocationCount": self.get_skillInvocationCount(duration),
                "skillUserRank": self.get_skillUserRank(duration),
                "skillInvocationRank": self.get_skillInvocationRank(duration),
                "skillInvocationWeek": self.get_skillInvocationWeek(),
                "peakHours": self.get_peakHours(duration),
                "kiroPeakHours": self.get_kiroPeakHours(duration),
            }
        except Exception as e:
            log.error(f"Failed to obtain feedback data: {str(e)}")
            return {
                "visitCount": 0,
                "webUserCount": 0,
                "questionCount": 0,
                "sessionCount": 0,
                "sessionQuestionCount": 0,
                "questionForAgent": {"common": [], "series": []},
                "userForAgent": {"common": [], "series": []},
                "sessionForAgent": {"common": [], "series": []},
                "sessionCountTrend": {"common": [], "series": []},
                "questionCountTrend": {"common": [], "series": []},
                "visitCountTrend": {"common": [], "series": []},
                "webUserCountTrend": {"common": [], "series": []},
                "agentQuestionWeek": [],
                "agentSessionWeek": [],
                "agentUserWeek": [],
                "kiroUserCount": 0,
                "kiroQuestionCount": 0,
                "kiroSessionCount": 0,
                "kiroSessionQuestionCount": 0,
                "kiroQuestionForAgent": {"common": [], "series": []},
                "kiroUserForAgent": {"common": [], "series": []},
                "kiroSessionForAgent": {"common": [], "series": []},
                "kiroSessionChatOnlyForAgent": {"common": [], "series": []},
                "kiroSessionCountTrend": {"common": [], "series": []},
                "kiroQuestionCountTrend": {"common": [], "series": []},
                "kiroUserCountTrend": {"common": [], "series": []},
                "kiroVisitorCountTrend": {"common": [], "series": []},
                "kiroAgentQuestionWeek": [],
                "kiroAgentSessionWeek": [],
                "kiroAgentVisitorWeek": [],
                "kiroAgentUserWeek": [],
                "kiroAgentQuestionTrend": {"series": [], "common": []},
                "agentQuestionTrend": {"series": [], "common": []},
                "skillUserCount": 0,
                "skillCount": 0,
                "skillSessionCount": 0,
                "skillInvocationCount": 0,
                "skillUserRank": {"common": [], "series": []},
                "skillInvocationRank": {"common": [], "series": []},
                "skillInvocationWeek": [],
                "peakHours": {m: {"common": [f"{h:02d}" for h in range(24)], "series": [{"name": m, "values": [0]*24}]} for m in ("question","session","visitor","user")},
                "kiroPeakHours": {m: {"common": [f"{h:02d}" for h in range(24)], "series": [{"name": m, "values": [0]*24}]} for m in ("question","session","visitor","user")},
            }

    def get_peakHours(self, duration):
        """Get peak hours for question/session/visitor/user for web"""
        common = [f"{h:02d}" for h in range(24)]
        empty = [0]*24
        result = {
            "question": {"common": common, "series": [{"name": "Questions", "values": list(empty)}]},
            "session": {"common": common, "series": [{"name": "Sessions", "values": list(empty)}]},
            "visitor": {"common": common, "series": [{"name": "Visitors", "values": list(empty)}]},
            "user": {"common": common, "series": [{"name": "Users", "values": list(empty)}]},
        }
        try:
            # question
            sql = f"""SELECT HOUR(create_time) AS h, COUNT(*) AS cnt FROM t_session_chat_history
                WHERE create_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                AND question_context IS NOT NULL AND question_context != ''
                GROUP BY HOUR(create_time) ORDER BY h;"""
            res = self.primary_db_manager.execute_query(sql)
            if res.success:
                counts = {int(r['h']): int(r['cnt']) for r in res.data}
                result["question"]["series"][0]["values"] = [counts.get(h, 0) for h in range(24)]
            # session
            sql = f"""SELECT HOUR(create_time) AS h, COUNT(DISTINCT id) AS cnt FROM t_session
                WHERE create_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY) AND status = 1
                GROUP BY HOUR(create_time) ORDER BY h;"""
            res = self.primary_db_manager.execute_query(sql)
            if res.success:
                counts = {int(r['h']): int(r['cnt']) for r in res.data}
                result["session"]["series"][0]["values"] = [counts.get(h, 0) for h in range(24)]
            # visitor
            sql = f"""SELECT HOUR(login_time) AS h, COUNT(*) AS cnt FROM t_sys_user_login_log
                WHERE login_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                GROUP BY HOUR(login_time) ORDER BY h;"""
            res = self.primary_db_manager.execute_query(sql)
            if res.success:
                counts = {int(r['h']): int(r['cnt']) for r in res.data}
                result["visitor"]["series"][0]["values"] = [counts.get(h, 0) for h in range(24)]
            # user
            sql = f"""SELECT HOUR(login_time) AS h, COUNT(DISTINCT eid) AS cnt FROM t_sys_user_login_log
                WHERE login_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                GROUP BY HOUR(login_time) ORDER BY h;"""
            res = self.primary_db_manager.execute_query(sql)
            if res.success:
                counts = {int(r['h']): int(r['cnt']) for r in res.data}
                result["user"]["series"][0]["values"] = [counts.get(h, 0) for h in range(24)]
            return result
        except Exception as e:
            log.error(f"[get_peakHours] Error: {str(e)}")
            return result

    def get_kiroPeakHours(self, duration):
        """Get peak hours for question/session/visitor/user for kiro cli"""
        common = [f"{h:02d}" for h in range(24)]
        empty = [0]*24
        result = {
            "question": {"common": common, "series": [{"name": "Questions", "values": list(empty)}]},
            "session": {"common": common, "series": [{"name": "Sessions", "values": list(empty)}]},
            "visitor": {"common": common, "series": [{"name": "Visitors", "values": list(empty)}]},
            "user": {"common": common, "series": [{"name": "Users", "values": list(empty)}]},
        }
        try:
            # question
            sql = f"""SELECT HOUR(start_time) AS h, COUNT(*) AS cnt FROM t_user_kirocli_chat_history
                WHERE start_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                GROUP BY HOUR(start_time) ORDER BY h;"""
            res = self.primary_db_manager.execute_query(sql)
            if res.success:
                counts = {int(r['h']): int(r['cnt']) for r in res.data}
                result["question"]["series"][0]["values"] = [counts.get(h, 0) for h in range(24)]
            # session (distinct session_id from both tables)
            sql = f"""SELECT h, COUNT(*) AS cnt FROM (
                SELECT HOUR(start_time) AS h, session_id FROM t_user_kirocli_chat_history WHERE start_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                UNION SELECT HOUR(open_time) AS h, session_id FROM t_user_kirocli_agent_log WHERE open_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                ) t GROUP BY h ORDER BY h;"""
            res = self.primary_db_manager.execute_query(sql)
            if res.success:
                counts = {int(r['h']): int(r['cnt']) for r in res.data}
                result["session"]["series"][0]["values"] = [counts.get(h, 0) for h in range(24)]
            # visitor (same as session for kiro)
            result["visitor"] = result["session"]
            # user (distinct user per hour)
            sql = f"""SELECT h, COUNT(DISTINCT user) AS cnt FROM (
                SELECT HOUR(start_time) AS h, user FROM t_user_kirocli_chat_history WHERE start_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                UNION ALL SELECT HOUR(open_time) AS h, user FROM t_user_kirocli_agent_log WHERE open_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                ) t GROUP BY h ORDER BY h;"""
            res = self.primary_db_manager.execute_query(sql)
            if res.success:
                counts = {int(r['h']): int(r['cnt']) for r in res.data}
                result["user"]["series"][0]["values"] = [counts.get(h, 0) for h in range(24)]
            return result
        except Exception as e:
            log.error(f"[get_kiroPeakHours] Error: {str(e)}")
            return result

    def get_feedbackDetail(self, duration):
        try:
            sql = f"""
                SELECT
                eid,
                session_id,
                question_context,
                answer_context,
                rating,
                comment,
                agent,
                update_time
            FROM t_session_chat_history
            WHERE
                create_time >= DATE_SUB(CURDATE(), INTERVAL {duration} DAY)
                AND agent IS NOT NULL
                AND question_context IS NOT NULL
                AND question_context != ''
                AND comment IS NOT NULL
                AND comment != ''
            ORDER BY update_time DESC;
            """
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(
                    f"[get_feedbackDetail] Query failed : {res.error.get('message', 'Unknown error')}")

            resp = res.data
            return resp

        except Exception as e:
            log.error(f"[get_feedbackDetail] System error: {str(e)}")
            return [{}]

    @cost_time_without_pre_log
    def get_feedback_detail(self, req: ReqVo.FeedbackDuration):
        duration_map = {
            0: 30,
            1: 90,
            2: 180,
            3: 360,
            4: 1080,
            5: 1,
            6: 7
        }
        duration = duration_map.get(req.selectedDropdownValue, 1080)

        try:

            return {
                "feedbackDetail": self.get_feedbackDetail(duration),
            }
        except Exception as e:
            log.error(f"Failed to obtain feedback data: {str(e)}")
            return {
                "feedbackDetail": [],
            }


    def get_accountApproval(self, duration):
        try:
            sql = f"""
                SELECT
                id,
                eid,
                email,
                user_name,
                solu_group,
                approver,
                create_time,
                update_time
            FROM t_sys_user
            WHERE
                status = 0
                AND create_time >= date_sub(current_date(), interval {duration} day)
            ORDER BY create_time DESC;
            """
            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(
                    f"[get_accountApproval] Query failed : {res.error.get('message', 'Unknown error')}")

            resp = res.data
            return resp

        except Exception as e:
            log.error(f"[get_accountApproval] System error: {str(e)}")
            return [{}]

    @cost_time_without_pre_log
    def get_account_pending(self, req: ReqVo.Account):
        duration_map = {
            0: 30,
            1: 90,
            2: 180,
            3: 360,
            4: 1080,
            5: 1,
            6: 7
        }
        duration = duration_map.get(req.selectedDropdownValue, 1080)

        try:

            return {
                "accountApproval": self.get_accountApproval(duration),
            }
        except Exception as e:
            log.error(f"[get_account_pending]Failed to obtain account approval data: {str(e)}")
            return {
                "accountApproval": [],
            }

    @cost_time_without_pre_log
    def approve_account(self, req: ReqVo.AccountPendingApproval):
        try:
            duration_map = {
            0: 30,
            1: 90,
            2: 180,
            3: 360,
            4: 1080
            }
            duration = duration_map.get(req.selectedDropdownValue, 1080)
            sql = f"""
                UPDATE t_sys_user
                SET status = 1,
                    solu_group = '{req.solu_group}',
                    approver = '{req.approver}',
                    approval_time = NOW()
                WHERE id = {req.idx};
            """
            res = self.primary_db_manager.execute_update(sql)
            if not res.success:
                raise RuntimeError(
                    f"[approve_account] Update account failed : {res.error.get('message', 'Unknown error')}")
            else:
                resp = self.get_accountApproval(duration)
                return resp

        except Exception as e:
            log.error(f"[approve_account]Failed to approve account data: {str(e)}")
            return {
                "accountApproval": [{}],
            }

    @cost_time_without_pre_log
    def delete_account(self, req: ReqVo.AccountId):
        try:
            duration_map = {
            0: 30,
            1: 90,
            2: 180,
            3: 360,
            4: 1080
            }
            duration = duration_map.get(req.selectedDropdownValue, 1080)
            approvalOrNot = req.getApprovalData

            # Check if user was previously approved
            sql_check = f"""
                SELECT approval_time, prev_solu_group FROM t_sys_user WHERE id = {req.idx}
            """
            check_res = self.primary_db_manager.execute_query(sql_check)

            if check_res.success and check_res.data and check_res.data[0].get('approval_time'):
                # Previously approved: restore to approved state instead of deleting
                prev_group = check_res.data[0].get('prev_solu_group')
                if prev_group:
                    sql = f"""
                        UPDATE t_sys_user
                        SET status = 1, solu_group = '{prev_group}', prev_solu_group = NULL, update_time = NOW()
                        WHERE id = {req.idx}
                    """
                else:
                    sql = f"""
                        UPDATE t_sys_user
                        SET status = 1, update_time = NOW()
                        WHERE id = {req.idx}
                    """
            else:
                # Never approved: delete the record
                sql = f"""
                    DELETE FROM t_sys_user
                    WHERE id = {req.idx};
                """

            res = self.primary_db_manager.execute_update(sql)
            if not res.success:
                raise RuntimeError(
                    f"[delete_account] Delete account failed : {res.error.get('message', 'Unknown error')}")
            else:
                if approvalOrNot == True:
                    resp = {"accountApproval": self.get_accountApproval(duration)}
                else:
                    resp = {"accountAll": self.get_accountAll(duration)}
                return resp

        except Exception as e:
            log.error(f"[delete_account]Failed to delete account data: {str(e)}")
            return {
                "accountApproval": [{}],
            }


    def get_accountAll(self, duration):
        try:
            sql = f"""
                SELECT
                    id,
                    eid,
                    email,
                    user_name,
                    solu_group,
                    approver,
                    create_time,
                    update_time,
                    `order`,
                    sso_order
                FROM t_sys_user
                WHERE
                    status IN (0,1,2)
                    AND create_time >= date_sub(current_date(), interval {duration} day)
                    AND eid != 'ejiomaa'
                ORDER BY create_time DESC;
            """

            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(
                    f"[get_accountAll] Query failed : {res.error.get('message', 'Unknown error')}")

            resp = res.data
            return resp

        except Exception as e:
            log.error(f"[get_accountAll] System error: {str(e)}")
            return [{}]

    def get_accountSso(self, duration):
        try:
            sql = f"""
                SELECT
                    id,
                    user_name,
                    eid,
                    email,
                    basic_order,
                    login_time,
                    solu_group,
                    sso_order
                FROM t_sys_user_login_log
                WHERE
                    login_time >= date_sub(current_date(), interval {duration} day)
                    AND eid != 'ejiomaa'
                ORDER BY login_time DESC;
            """

            res = self.primary_db_manager.execute_query(sql)
            if not res.success:
                raise RuntimeError(
                    f"[get_accountSso] Query failed : {res.error.get('message', 'Unknown error')}")

            resp = res.data
            return resp

        except Exception as e:
            log.error(f"[get_accountSso] System error: {str(e)}")
            return [{}]

    @cost_time_without_pre_log
    def get_account_all(self, req: ReqVo.Account):
        duration_map = {
            0: 30,
            1: 90,
            2: 180,
            3: 360,
            4: 1080,
            5: 1,
            6: 7
        }
        duration = duration_map.get(req.selectedDropdownValue, 1080)

        try:

            return {
                "accountAll": self.get_accountAll(duration),
            }
        except Exception as e:
            log.error(f"[get_account_all]Failed to obtain account all data: {str(e)}")
            return {
                "accountAll": [],
            }

    @cost_time_without_pre_log
    def get_account_sso(self, req: ReqVo.Account):
        duration_map = {
            0: 30,
            1: 90,
            2: 180,
            3: 360,
            4: 1080,
            5: 1,
            6: 7
        }
        duration = duration_map.get(req.selectedDropdownValue, 1080)

        try:

            return {
                "accountSso": self.get_accountSso(duration),
            }
        except Exception as e:
            log.error(f"[get_account_sso]Failed to obtain account sso data: {str(e)}")
            return {
                "accountSso": [],
            }
