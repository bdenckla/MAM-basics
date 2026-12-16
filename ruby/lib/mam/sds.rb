# SPDX-License-Identifier: GPL-3.0-only
require 'json'

module MAM
  module SDS
    class SDSError < ArgumentError; end
    SCHEMA = 'mam-sheva-dagesh-sidecar-v2'
    TABLES = JSON.parse(File.read(File.join(__dir__, 'tables.json'), encoding: 'UTF-8'))
    WRAPPERS = ['מ:אות-ג', 'מ:אות-ק', 'מ:אות תלויה'].freeze
    PUNCTUATION = {'מ:לגרמיה-2' => "\u05c0", 'מ:פסק' => "\u2016"}.freeze
    module_function

    def need(ok, message)
      raise SDSError, message unless ok
    end

    def keys(value, fields, label)
      need(value.is_a?(Hash) && value.keys.all? { |key| key.is_a?(String) } && value.length == fields.length && fields.all? { |key| value.key?(key) }, "#{label}: unknown or missing fields")
    end

    def position(value, minimum)
      value.is_a?(Integer) && value >= minimum && value <= 9_007_199_254_740_991
    end

    def letter(c)
      c && c >= 0x5d0 && c <= 0x5ea
    end

    def point(c)
      c == 0x5b0 || c == 0x5bc
    end

    def dependency(c)
      (0x5b0..0x5bd).cover?(c) || [0x5c1, 0x5c2, 0x5c7, 0x5c8, 0x5c9, 0xfb1e].include?(c)
    end

    def other(c)
      (0x591..0x5af).cover?(c) || (0x5be..0x5c0).cover?(c) || (0x5c3..0x5c6).cover?(c) || [0x34f, 32, 126].include?(c)
    end

    def silluq_mark(c)
      (0x591..0x5bd).cover?(c) || [0x5bf, 0x5c1, 0x5c2, 0x5c4, 0x5c5, 0x5c7, 0x5c8, 0x5c9, 0xfb1e].include?(c)
    end

    def priority(c)
      {0x5c1 => 0, 0x5c2 => 1, 0x5bc => 2, 0x5c9 => 2}.fetch(c, 3)
    end

    def fold(text)
      text.codepoints.map { |c| c == 0x5c8 ? 0x5b0 : c == 0x5c9 ? 0x5bc : c }.pack('U*')
    end

    def clusters(text)
      text.codepoints.each_with_object([]) do |c, parts|
        if letter(c) || parts.empty? then parts << [c] else parts[-1] << c end
      end
    end

    def characters(text, path)
      chars = text.codepoints
      need(chars.all? { |c| letter(c) || dependency(c) || other(c) }, "unclassified Scripture character at #{path.inspect}")
      chars
    end

    def reduce_form(text, path)
      kept = characters(text, path).select { |c| letter(c) || dependency(c) }.pack('U*')
      clusters(kept).flat_map do |part|
        letter(part[0]) ? [part[0], *part.drop(1).each_with_index.sort_by { |c, i| [priority(c), i] }.map(&:first)] : part
      end.pack('U*')
    end

    def rules(text)
      parts = clusters(text)
      letters = parts.map(&:first).select { |c| letter(c) }
      tetra = letters.last(4) == 'יהוה'.codepoints
      previous = false
      index = 0
      parts.flat_map do |part|
        first, *marks = part
        next part unless letter(first)
        vocal = marks.include?(0xfb1e) || (!tetra && (index.zero? || (index < letters.length - 1 && (previous || marks.include?(0x5bc)))))
        strong = 'בגדכךפףת'.codepoints.include?(first) ? index > 0 && !previous : !'ואה'.codepoints.include?(first)
        previous = marks.include?(0x5b0)
        index += 1
        [first, *marks.map { |c| c == 0x5b0 && vocal ? 0x5c8 : c == 0x5bc && strong ? 0x5c9 : c }]
      end.pack('U*')
    end

    def validate_form(form, where)
      need(form.is_a?(String) && letter(form.codepoints.first) && reduce_form(form, where) == form, "invalid reduced form at #{where}")
      predicted = rules(fold(form))
      need(predicted != form, "redundant sidecar entry at #{where}")
      predicted_parts = clusters(predicted)
      clusters(form).each_with_index do |part, i|
        need(part.count { |c| [0x5b0, 0x5c8].include?(c) } <= 1 && part.count { |c| [0x5bc, 0x5c9].include?(c) } <= 1, "duplicate shewa or dot at #{where}")
        need(!predicted_parts[i].include?(0x5c9) || part.include?(0x5c9) || 'בגדכךפףת'.codepoints.include?(part[0]), "invalid generic dot at #{where}")
      end
    end

    def template(node, path)
      need(node.is_a?(Hash) && node['tmpl_name'].is_a?(String) && (node.keys - ['tmpl_name', 'tmpl_params']).empty?, "invalid template at #{path.inspect}")
      name = node['tmpl_name'].tr('"', '״')
      policy = TABLES['templates'][name]
      need(policy, "unknown template #{name} at #{path.inspect}")
      params = node.fetch('tmpl_params', {})
      need(params.is_a?(Hash) && (policy['required'] - params.keys).empty? && (params.keys - policy['required'] - policy['optional']).empty?, "invalid parameters at #{path.inspect}")
      [name, policy, params, path + ['tmpl_params']]
    end

    def single(value, path)
      value, path = value[0], path + [0] if value.is_a?(Array) && value.length == 1
      need(value.is_a?(String), "expected single string at #{path.inspect}")
      [value, path]
    end

    def qere(params, path)
      bracketed = single(params['1'], path + ['1'])
      plain = single(params['2'], path + ['2'])
      need(bracketed[0] == "[#{plain[0]}]", "bracketed qere differs at #{path.inspect}")
      [plain, bracketed]
    end

    def special(params, path)
      continuous = single(params['2'], path + ['2'])
      interrupted = params['1']
      pieces = (interrupted.is_a?(Array) ? interrupted : [interrupted]).each_with_index.map do |node, i|
        p = path + ['1'] + (interrupted.is_a?(Array) ? [i] : [])
        next [node, p] if node.is_a?(String)
        name, _, child, cp = template(node, p)
        next single(child['1'], cp + ['1']) if WRAPPERS.include?(name)
        need(PUNCTUATION.key?(name), "unknown special-letter content at #{p.inspect}")
        [PUNCTUATION[name], nil]
      end
      need(pieces.map(&:first).join == continuous[0], "special-letter copies differ at #{path.inspect}")
      [pieces, continuous]
    end

    def validate_tree(node, path)
      return if node.is_a?(String)
      if node.is_a?(Array)
        node.each_with_index { |child, i| validate_tree(child, path + [i]) }
        return
      end
      name, _, params, pp = template(node, path)
      qere(params, pp) if name == 'קרי ולא כתיב'
      special(params, pp) if name == 'מ:אות-מיוחדת-במילה'
      if name == 'מ:סילוק לפני געיה'
        text = single(params['1'], pp + ['1'])[0].codepoints
        pos = single(params['2'], pp + ['2'])[0].codepoints
        index = pos.index(0x5bd)
        need(letter(text[0]) && index && index > 0 && pos.count(0x5bd) == 1 && pos.reject { |c| c == 0x5bd } == text.select { |c| letter(c) } && text.all? { |c| letter(c) || silluq_mark(c) }, "invalid silluq position at #{pp.inspect}")
        marks = clusters(text.pack('U*')).map { |part| part.count(0x5bd) }
        need(marks.all? { |n| n <= 1 } && marks[index - 1] == 1 && marks.drop(index).include?(1), "silluq scaffold disagrees at #{pp.inspect}")
      end
      params.each { |key, child| validate_tree(child, pp + [key]) }
    end

    def close_atoms(pending, atoms)
      atoms.concat(pending.reject(&:empty?))
      [[]]
    end

    def append_text(text, path, pending, atoms)
      need(fold(text) == text, "expected generic Scripture at #{path.inspect}")
      chars = characters(text, path)
      start = 0
      (0..chars.length).each do |offset|
        boundary = [32, 0x5be, 126].include?(chars[offset])
        next if !boundary && offset < chars.length
        if offset > start
          fragment = [path, start, chars[start...offset]]
          pending = pending.map { |atom| atom + [fragment] }
        end
        pending = close_atoms(pending, atoms) if boundary
        start = offset + 1
      end
      pending
    end

    def aliases_for(aliases, source, target, start)
      source[0].codepoints.each_with_index do |c, offset|
        (aliases[[source[1], offset]] ||= []) << [target, start + offset] if point(c)
      end
    end

    def walk(node, path, pending, atoms, aliases)
      return pending if node == '__'
      return close_atoms(pending, atoms) if node == "\u05c6__"
      return append_text(node, path, pending, atoms) if node.is_a?(String)
      if node.is_a?(Array)
        node.each_with_index { |child, i| pending = walk(child, path + [i], pending, atoms, aliases) }
        return pending
      end
      _, policy, params, pp = template(node, path)
      field = ->(key) { walk(params[key], pp + [key], pending, atoms, aliases) }
      case policy['role']
      when 'text' then field.call(policy['fields'][0])
      when 'choice' then policy['fields'].flat_map { |key| field.call(key) }.uniq { |atom| atom.map { |p, o, _| [p, o] } }
      when 'boundary' then close_atoms(pending, atoms)
      when 'copy' then pending
      when 'qere-only'
        plain, bracketed = qere(params, pp)
        aliases_for(aliases, plain, bracketed[1], 1)
        append_text(plain[0], plain[1], pending, atoms)
      when 'special-letter'
        pieces, continuous = special(params, pp)
        offset = 0
        pieces.each do |piece|
          aliases_for(aliases, piece, continuous[1], offset) if piece[1]
          offset += piece[0].codepoints.length
        end
        field.call('1')
      else raise SDSError, "unclassified template at #{path.inspect}"
      end
    end

    def fresh(value)
      case value
      when Hash then value.to_h { |key, child| [key.dup, fresh(child)] }
      when Array then value.map { |child| fresh(child) }
      when String then value.dup
      else value
      end
    end

    def apply_sds(verse, sidecar)
      keys(verse, %w[book chapter verse row], 'verse')
      keys(sidecar, %w[schema book chapter verse entries], 'sidecar')
      need(TABLES['books'].include?(verse['book']) && position(verse['chapter'], 1) && position(verse['verse'], 1), 'invalid verse identity')
      need(sidecar['schema'] == SCHEMA && %w[book chapter verse].all? { |key| sidecar[key].class == verse[key].class && sidecar[key] == verse[key] }, 'sidecar schema or identity differs')
      need(sidecar['entries'].is_a?(Array), 'entries must be an array')
      entries = {}
      sidecar['entries'].each do |entry|
        keys(entry, %w[path offset form], 'entry')
        p, o, f = entry.values_at('path', 'offset', 'form')
        need(p.is_a?(Array) && p.length >= 2 && p[0].is_a?(Integer) && p[0] == 2 && p.all? { |k| k.is_a?(String) || position(k, 0) } && position(o, 0), 'invalid address')
        key = [p, o]
        need(!entries.key?(key), 'duplicate address')
        validate_form(f, key.inspect)
        entries[key] = f
      end
      row = verse['row']
      need(row.is_a?(Array) && row.length == 3 && row.all? { |c| c.is_a?(Array) }, 'row must contain three cell arrays')
      validate_tree(row, [])
      atoms, aliases, votes, seen = [], {}, {}, {}
      close_atoms(walk(row[2], [2], [[]], atoms, aliases), atoms)
      atoms.each do |atom|
        chars = atom.flat_map { |_, _, cs| cs }
        anchor = atom.find { |_, _, cs| cs.any? { |c| letter(c) } }
        unless anchor
          need(chars.none? { |c| point(c) }, 'point outside Hebrew atom')
          next
        end
        where = [anchor[0], anchor[1] + anchor[2].index { |c| letter(c) }]
        text = chars.pack('U*')
        form = entries[where]
        if form
          seen[where] = true
          need(reduce_form(text, where.inspect) == fold(form), "form mismatch at #{where.inspect}")
          selected = clusters(form)
          index = 0
          marked = clusters(text).flat_map do |part|
            next part unless letter(part[0])
            supplied = selected[index]
            index += 1
            part.map { |c| c == 0x5b0 && supplied.include?(0x5c8) ? 0x5c8 : c == 0x5bc && supplied.include?(0x5c9) ? 0x5c9 : c }
          end
        else
          marked = rules(text).codepoints
        end
        cursor = 0
        atom.each do |p, offset, cs|
          cs.each_with_index do |c, i|
            next unless point(c)
            key = [p, offset + i]
            mark = marked[cursor + i]
            need(!votes.key?(key) || votes[key] == mark, "competing distinctions at #{key.inspect}")
            votes[key] = mark
          end
          cursor += cs.length
        end
      end
      need((entries.keys - seen.keys).empty?, 'absent or ineligible sidecar address')
      result = fresh(verse)
      replacements = {}
      votes.each do |key, mark|
        next unless [0x5c8, 0x5c9].include?(mark)
        ([key] + aliases.fetch(key, [])).each { |p, o| (replacements[p] ||= {})[o] = mark }
      end
      replacements.each do |p, marks|
        parent = p[0...-1].reduce(result['row']) { |n, k| n[k] }
        parent[p[-1]] = parent[p[-1]].codepoints.each_with_index.map { |c, i| marks.fetch(i, c) }.pack('U*')
      end
      result
    end
  end
end
