from flask import Blueprint, request, redirect, url_for, render_template, session, flash
from wtforms import TextAreaField, SubmitField
from flask_wtf import FlaskForm
from wtforms.validators import DataRequired, Length
from .db import get_db

bp = Blueprint('notes', __name__)

class NoteForm(FlaskForm):
    content = TextAreaField('Nueva nota', validators=[DataRequired(), Length(min=1, max=500)])
    submit = SubmitField('Guardar')

def login_required(view):
    def wrapped(*args, **kwargs):
        if 'user_id' not in session:
            flash('Debes iniciar sesión', 'warning')
            return redirect(url_for('auth.login'))
        return view(*args, **kwargs)
    wrapped.__name__ = view.__name__
    return wrapped

@bp.route('/notes', methods=['GET', 'POST'])
@login_required
def notes():
    form = NoteForm()
    db = get_db()
    if form.validate_on_submit():
        db.execute('INSERT INTO note (user_id, content) VALUES (?, ?)', (session['user_id'], form.content.data))
        db.commit()
        flash('Nota creada.', 'success')
        return redirect(url_for('notes.notes'))
    notes = db.execute('SELECT * FROM note WHERE user_id = ? ORDER BY created_at DESC', (session['user_id'],)).fetchall()
    return render_template('dashboard.html', form=form, notes=notes)
