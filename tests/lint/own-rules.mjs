// Two rules ESLint does not have, both from faults that really happened (how-i-build §5 and §7b).

const EMPTY_VALUE = /^(null|undefined|\[\]|false|\{\})$/;
const CODE = /(\bif\s*\(.*\)\s*\{|;\s*return;?\s*\}|\breturn;\s*\})/;

/** An error that is caught and dropped, with no comment on that line (or inside) saying why it is safe. */
const noHiddenError = {
  meta: { type: 'problem', schema: [], messages: { hidden: 'An error is dropped here. Handle it, or say in a comment on this line why that is safe (how-i-build §5).' } },
  create(context) {
    const source = context.sourceCode;
    const hasReason = (node) => source.getAllComments().some((c) =>
      (c.range[0] >= node.range[0] && c.range[1] <= node.range[1])
      || (c.loc.start.line === node.loc.end.line && c.range[0] >= node.range[1]));
    const check = (node) => { if (!hasReason(node)) context.report({ node, messageId: 'hidden' }); };
    return {
      CatchClause(node) {
        if (node.body.body.length === 0) check(node);
      },
      'CallExpression[callee.property.name="catch"]'(node) {
        const answer = node.arguments[0];
        if (!answer || !/Function/.test(answer.type)) return;
        const body = answer.body;
        const empty = body.type === 'BlockStatement' ? body.body.length === 0 : EMPTY_VALUE.test(source.getText(body));
        if (empty) check(answer);
      },
    };
  },
};

/** Code that ended up behind a // and never runs. */
const noCodeInComment = {
  meta: { type: 'problem', schema: [], messages: { code: 'This comment looks like code that no longer runs (how-i-build §7b).' } },
  create(context) {
    return {
      Program() {
        for (const comment of context.sourceCode.getAllComments()) {
          if (comment.type === 'Line' && CODE.test(comment.value)) context.report({ loc: comment.loc, messageId: 'code' });
        }
      },
    };
  },
};

export default { rules: { 'no-hidden-error': noHiddenError, 'no-code-in-comment': noCodeInComment } };
