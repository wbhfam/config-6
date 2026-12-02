"""Вычисление констант и выражений учебного языка."""

from cfgparse import ConfigError


def statements_of(tree):
    """Раскрыть обёртки statement в объявления и выражения."""
    return [wrapper.children[0] for wrapper in tree.children]


def collect_defs(tree):
    """Собрать сырые правые части всех объявлений по порядку."""
    defs = {}
    order = []
    for stmt in statements_of(tree):
        if stmt.data == "const_def":
            name = stmt.children[1].value
            if name in defs:
                raise ConfigError("повторное объявление: %s" % name)
            defs[name] = stmt.children[0]
            order.append(name)
    return defs, order


def eval_number(node, defs, cache, busy):
    """Вычислить числовой узел в целое число."""
    del defs, cache, busy
    return int(node.children[0].value)


def eval_string(node, defs, cache, busy):
    """Вычислить строковый узел без обёртки @ и кавычек."""
    del defs, cache, busy
    return node.children[0].value[2:-1]


def eval_dict(node, defs, cache, busy):
    """Вычислить словарь попарно."""
    result = {}
    for pair in node.children:
        key = pair.children[0].value
        result[key] = eval_node(pair.children[1], defs, cache, busy)
    return result


def eval_ref(node, defs, cache, busy):
    """Вычислить ссылку на константу."""
    return eval_name(node.children[0].value, defs, cache, busy)


def eval_wrapped(node, defs, cache, busy):
    """Вычислить узел-обёртку значения."""
    return eval_node(node.children[0], defs, cache, busy)


HANDLERS = {
    "number": eval_number,
    "string": eval_string,
    "dict": eval_dict,
    "ref": eval_ref,
    "value": eval_wrapped,
}


def eval_node(node, defs, cache, busy):
    """Вычислить узел значения в число, строку или словарь."""
    try:
        handler = HANDLERS[node.data]
    except KeyError:
        raise ConfigError("неизвестный узел") from None
    return handler(node, defs, cache, busy)


def eval_name(name, defs, cache, busy):
    """Вычислить константу с запоминанием и проверкой циклов."""
    if name in cache:
        return cache[name]
    if name in busy:
        raise ConfigError("кольцевая ссылка: %s" % name)
    if name not in defs:
        raise ConfigError("неизвестное имя: %s" % name)
    busy.add(name)
    value = eval_node(defs[name], defs, cache, busy)
    busy.remove(name)
    cache[name] = value
    return value


def evaluate(tree):
    """Вычислить итоги верхнего уровня с именами для YAML."""
    defs, order = collect_defs(tree)
    cache = {}
    for name in order:
        eval_name(name, defs, cache, set())
    results = []
    auto = 0
    for stmt in statements_of(tree):
        if stmt.data == "expr_stmt":
            node = stmt.children[0]
            value = eval_node(node, defs, cache, set())
            inner = node.children[0]
            if inner.data == "ref":
                out_name = inner.children[0].value
            else:
                auto += 1
                out_name = "result_%d" % auto
            if any(out_name == old for old, _ in results):
                raise ConfigError("повторное значение: %s" % out_name)
            results.append((out_name, value))
    return results
